import network as network_module
import models as models_module
import io_manager as io_manager_module
import config as config_module
import filter as filter_module
import db as database_module
import util.help as help_module
import json
import time
import random
import ui as user_interface_module
import csv
import datetime
import threading
import concurrent.futures as concurrent_futures
import os
import network_health as network_health_module
import web_server as web_server_module
import requests
import sys
import hashlib
import traceback
import queue
import asyncio
import uvloop
from shared_state import state as system_state
from worker import ScrapeWorker

# --- Queues for Thread-Safe Operations ---

db_write_queue = queue.Queue()
csv_write_queue = queue.Queue()

def database_writer_thread():
    """Serializes all database write operations."""
    while True:
        item = db_write_queue.get()
        if item is None: break
        try:
            if isinstance(item, tuple) and len(item) == 2:
                query, params = item
                database_module.Q(query, params)
            elif callable(item):
                item()
        except Exception as e:
            print(f"DB WRITER ERROR: {e}")
        finally:
            db_write_queue.task_done()

def csv_writer_thread():
    """Serializes all CSV write operations for real-time appending."""
    while True:
        item = csv_write_queue.get()
        if item is None: break
        try:
            if isinstance(item, tuple) and len(item) == 2:
                row, file_path = item
                io_manager_module.append_to_csv(models_module.BONUS_HEADERS, row, file_path=file_path)
            else:
                io_manager_module.append_to_csv(models_module.BONUS_HEADERS, item)
        except Exception as e:
            print(f"CSV WRITER ERROR: {e}")
        finally:
            csv_write_queue.task_done()

# --- Helper Logic (Used by workers via Queue) ---

def handle_scrape_failure(url, all_credentials, db_queue):
    """Handles site failures via the write queue."""
    record = database_module.Q("SELECT status, failure_count, retest_count, alts_tried FROM t WHERE url=?", (url,))
    if not record: return
    status, failure_count, retest_count, alts_tried = record[0]
    alts_tried = json.loads(alts_tried) if alts_tried else []
    
    for user in all_credentials:
        if user not in alts_tried: alts_tried.append(user)
    
    if status == 'active':
        new_fc = failure_count + 1
        if new_fc >= 5:
            db_queue.put(("UPDATE t SET status='purgatory', failure_count=5, alts_tried=? WHERE url=?", (json.dumps(alts_tried), url)))
        else:
            db_queue.put(("UPDATE t SET failure_count=?, alts_tried=? WHERE url=?", (new_fc, json.dumps(alts_tried), url)))
    elif status == 'purgatory':
        new_rc = retest_count + 1
        if new_rc >= 5:
            db_queue.put(("UPDATE t SET status='pruned', retest_count=?, alts_tried=? WHERE url=?", (new_rc, json.dumps(alts_tried), url)))
        else:
            db_queue.put(("UPDATE t SET retest_count=?, alts_tried=? WHERE url=?", (new_rc, json.dumps(alts_tried), url)))

def process_deduplication(bonus, merchant_name, url, fingerprint, pv_score, expiration_date):
    """
    Handles deduplication. Returns unique_id if found, else None.
    Synchronous reads, queued writes.
    """
    existing_record = database_module.Q("SELECT unique_id, mirrors, verified FROM b WHERE fingerprint=?", (fingerprint,))
    if existing_record:
        unique_id, mirrors, verified = existing_record[0]
        if not verified and url not in str(mirrors):
            updated_mirrors = f"{mirrors},{url}"
            db_write_queue.put(("UPDATE b SET mirrors=?, last_seen_at=CURRENT_TIMESTAMP WHERE unique_id=?", (updated_mirrors, unique_id)))
        return unique_id

    existing_bonuses = database_module.Q("SELECT bonus_name, unique_id, mirrors, verified FROM b WHERE merchant_name=?", (merchant_name,))
    existing_names = [row[0] for row in existing_bonuses if row[0]]
    fuzzy_match_name = filter_module.is_fuzzy_duplicate(bonus.get('name'), existing_names)
    
    if fuzzy_match_name:
        match_record = next((row for row in existing_bonuses if row[0] == fuzzy_match_name), None)
        if match_record:
            unique_id, mirrors, verified = match_record[1], match_record[2], match_record[3]
            if not verified and url not in str(mirrors):
                updated_mirrors = f"{mirrors},{url}"
                db_write_queue.put(("UPDATE b SET mirrors=?, last_seen_at=CURRENT_TIMESTAMP WHERE unique_id=?", (updated_mirrors, unique_id)))
            return unique_id

    raw_json = json.dumps(bonus)
    raw_hash = hashlib.md5(raw_json.encode('utf-8')).hexdigest()
    db_write_queue.put(("INSERT OR IGNORE INTO raw_data(hash, json_data) VALUES(?,?)", (raw_hash, raw_json)))
    
    duplicate_content = database_module.Q("SELECT unique_id, mirrors, verified FROM b WHERE raw_json_hash=?", (raw_hash,))
    if duplicate_content:
        unique_id, mirrors, verified = duplicate_content[0]
        if not verified and url not in str(mirrors):
            updated_mirrors = f"{mirrors},{url}"
            db_write_queue.put(("UPDATE b SET mirrors=?, last_seen_at=CURRENT_TIMESTAMP WHERE unique_id=?", (updated_mirrors, unique_id)))
        return unique_id

    unique_id = f"{url}|{bonus.get('id')}"
    config_fields = models_module.extract_config_fields(bonus)
    config_values = [config_fields.get(f"conf_{k}") for k in models_module.CONFIGURATION_KEYS]
    
    core_columns = "unique_id,external_id,url,amount,perceived_value,raw_json_hash,expiration_date,fingerprint,mirrors,last_seen_at,merchant_name,bonus_name"
    all_columns = core_columns + "," + ",".join([f"conf_{k}" for k in models_module.CONFIGURATION_KEYS])
    placeholders = ",".join(["?"] * (12 + len(config_values)))
    
    values = (unique_id, bonus.get('id'), url, filter_module.safe_float(bonus.get('amount',0)), pv_score, raw_hash, 
              expiration_date.isoformat() if expiration_date else None, fingerprint, url, datetime.datetime.now().isoformat(), 
              merchant_name, bonus.get('name')) + tuple(config_values)
    
    db_write_queue.put((f"REPLACE INTO b({all_columns}) VALUES({placeholders})", values))
    return None

# --- Async Main Orchestration ---

async def main_async():
    database_module.I()
    io_manager_module.initialize_csv(models_module.BONUS_HEADERS, overwrite=True)
    io_manager_module.initialize_csv(models_module.BONUS_HEADERS, file_path='data/highvalue.csv', overwrite=True)
    io_manager_module.initialize_csv(models_module.BONUS_HEADERS, file_path='data/bonuses.csv', overwrite=True)
    
    # Start Writer Threads
    db_thread = threading.Thread(target=database_writer_thread, daemon=True)
    db_thread.start()
    
    csv_thread = threading.Thread(target=csv_writer_thread, daemon=True)
    csv_thread.start()
    
    config_module.UI_USER = os.getenv("BIE_ADMIN_USER", config_module.UI_USER)
    config_module.UI_PASS = os.getenv("BIE_ADMIN_PASS", config_module.UI_PASS)
    
    # Web Server runs in separate thread
    threading.Thread(target=web_server_module.start_server, daemon=True).start()
    
    if "-h" in sys.argv or "--help" in sys.argv:
        help_module.show_help(verbose=False)
        return
    if "--manual" in sys.argv:
        help_module.show_help(verbose=True)
        return

    save_raw = "--raw" in sys.argv or "-r" in sys.argv
    shuffle_mode = "--shuffle" in sys.argv or "-s" in sys.argv
    
    try:
        urls, credentials = config_module.parse_targets_and_credentials(force_shuffle=shuffle_mode)
        
        def get_task_for_url(url, creds):
            row = database_module.Q("SELECT username FROM t WHERE url=?", (url,))
            saved_user = row[0][0] if row else None
            if saved_user:
                for user, pwd in creds:
                    if user == saved_user: return (url, user, pwd)
            if not creds:
                print(f"[*] Warning: No credentials found for url: {url}")
                return (url, None, None) # Or handle this as an error
            return (url, creds[0][0], creds[0][1])

        tasks_list = [get_task_for_url(url, credentials) for url in urls]
        
        # Retest Scheduler
        metrics_res = database_module.Q("SELECT COUNT(*) FROM m")
        run_count = metrics_res[0][0] + 1 if metrics_res else 1
        if run_count % 5 == 0:
            p_urls = [r[0] for r in database_module.Q("SELECT url FROM t WHERE status='purgatory'")]
            tasks_list += [get_task_for_url(u, credentials) for u in p_urls]

        task_count = len(tasks_list)
        if task_count == 0:
            print("[!] No tasks found. Check in/urls.txt")
            return

        shared_stats = {'index': 0, 'successes': 0, 'failures': 0, 'total_bonuses': 0, 'new_bonuses': 0}
        locks = {'index': threading.Lock(), 'stats': threading.Lock()}
        
        ip_score, _ = network_health_module.c_ih(config_module.IP_KEY, '127.0.0.1')
        
        proxies = config_module.get_proxies()
        for p_str in proxies:
            database_module.Q("""
                INSERT INTO proxy_health (proxy, status, burn_count) 
                VALUES (?, 'active', 0)
                ON CONFLICT(proxy) DO UPDATE SET status='active', burn_count=0
            """, (p_str,))

        available_res = database_module.Q("""
            SELECT COUNT(*) FROM proxy_health 
            WHERE status = 'active' 
            OR (status = 'cooling' AND datetime(last_burn_ts, '+' || (burn_count * 12) || ' hours') < CURRENT_TIMESTAMP)
        """ )
        available_proxy_count = available_res[0][0] if available_res else 0

        num_workers = min(available_proxy_count + 1, task_count)
        if num_workers < 1: num_workers = 1
        
        # Display Initialization Dashboard
        user_interface_module.print_initialization_dashboard({
            'urls': task_count,
            'proxies': available_proxy_count,
            'workers': num_workers,
            'db_status': 'Healthy (WAL Mode)'
        })

        chunks = [tasks_list[i::num_workers] for i in range(num_workers)]
        
        print(f"Starting {num_workers} async workers (based on {available_proxy_count} healthy proxies)...")
        
        async with network_module.AsyncNetworkManager() as async_net:
            worker_tasks = []
            for i in range(num_workers):
                worker = ScrapeWorker(i, chunks[i], shared_stats, locks, task_count, ip_score, save_raw, proxies if i > 0 else None, credentials, num_workers, db_write_queue, csv_write_queue)
                worker_tasks.append(worker.run_async(async_net))
            
            await asyncio.gather(*worker_tasks)
            
        print("\n" + "="*40)
        print("RUN SUMMARY")
        print("="*40)
        print(f"Total Sites Processed: {shared_stats['index']}")
        print(f"Successes:           {shared_stats['successes']}")
        print(f"Failures:            {shared_stats['failures']}")
        print(f"Total Bonuses:       {shared_stats['total_bonuses']}")
        print(f"New Bonuses:         {shared_stats['new_bonuses']}")
        print("="*40 + "\n")

        db_write_queue.put(("INSERT INTO m(timestamp, total_scraped, new_bonuses, errors) VALUES(CURRENT_TIMESTAMP, ?, ?, ?)", 
             (shared_stats['total_bonuses'], shared_stats['new_bonuses'], shared_stats['failures'])))
            
    except Exception as e:
        traceback.print_exc()
        io_manager_module.log_error("FATAL", "500", str(e))
    finally:
        # Graceful shutdown
        db_write_queue.put(None)
        csv_write_queue.put(None)
        db_thread.join(timeout=15)
        csv_thread.join(timeout=15)
        print("Scraper run complete.")

if __name__ == "__main__":
    if "dash" in sys.argv:
        print("\n" + "="*40)
        print("BIE STANDALONE DASHBOARD")
        print("="*40)
        web_server_module.start_server()
        sys.exit(0)

    uvloop.install()
    asyncio.run(main_async())
