import json
import time
import random
import datetime
import os
import asyncio
import requests
import network as network_module
import parser as parser_module
import auth as auth_module
import api as api_module
import models as models_module
import io_manager as io_manager_module
import config as config_module
import filter as filter_module
import db as database
from shared_state import state as system_state

class ScrapeWorker:
    """
    Asynchronous worker logic. Hybrid model:
    - Thread executor for blocking cloudscraper calls.
    - Async IO for high-volume API requests.
    - Queued writes for real-time DB and CSV updates.
    """
    def __init__(self, worker_id, tasks, shared_stats, locks, total_task_count, ip_reputation, save_raw, proxies, all_credentials, num_workers, db_queue, csv_queue):
        self.worker_id = worker_id
        self.tasks = tasks
        self.shared_stats = shared_stats
        self.locks = locks
        self.total_task_count = total_task_count
        self.ip_reputation = ip_reputation
        self.save_raw = save_raw
        self.proxies = proxies
        self.all_credentials = all_credentials
        self.num_workers = num_workers
        self.db_queue = db_queue
        self.csv_queue = csv_queue
        self.proxy_ip = None
        self.sync_session = None

    async def run_async(self, async_net):
        try:
            if self.proxies:
                self.proxy_ip = network_module.get_next_healthy_proxy(config_module.IP_KEY)
                if not self.proxy_ip:
                    await self._update_progress_exhausted_async()
                    return

            self.sync_session = network_module.create_session(self.proxy_ip)

            for url, username, password in self.tasks:
                if system_state.is_stopped: break
                system_state.wait_for_resume()
                
                if self.proxy_ip:
                    status_res = await database.Q_async("SELECT status FROM proxy_health WHERE proxy=?", (self.proxy_ip,))
                    if not status_res or status_res[0][0] != 'active':
                        self.proxy_ip = network_module.get_next_healthy_proxy(config_module.IP_KEY)
                        if not self.proxy_ip: return
                        self.sync_session = network_module.create_session(self.proxy_ip)

                await self._process_site_async(url, username, password, async_net)

        except Exception as e:
            print(f"ASYNC WORKER {self.worker_id} FATAL: {e}")
            import traceback
            traceback.print_exc()

    async def _process_site_async(self, url, username, password, async_net):
        loop = asyncio.get_running_loop()
        task_start_time = time.perf_counter()
        
        await asyncio.sleep(random.uniform(config_module.MIN_DELAY, config_module.MAX_DELAY))
        
        html = ""
        try:
            html = await loop.run_in_executor(None, network_module.get_html, self.sync_session, url)
            merchant_id, merchant_name = await loop.run_in_executor(None, parser_module.get_merchant_details, html, self.sync_session, url)
            
            api_endpoint = api_module.get_api_endpoint(url)
            self.db_queue.put(("INSERT OR IGNORE INTO t(url,merchant_name) VALUES(?,?)", (url, merchant_name)))
            
            cached_session = io_manager_module.load_session(username, url)
            user_data = None
            if cached_session:
                try:
                    ts = datetime.datetime.fromisoformat(cached_session['timestamp']).replace(tzinfo=datetime.timezone.utc)
                    if (datetime.datetime.now(datetime.timezone.utc) - ts).total_seconds() < 21600:
                        self.sync_session.cookies.update(cached_session['cookie_jar'])
                        user_data = cached_session['session_data']
                except: pass
            
            if not user_data:
                user_data = await loop.run_in_executor(None, self._login_flow_sync, url, api_endpoint, username, password, merchant_id)
            
            cookies = self.sync_session.cookies.get_dict()
            payload = {
                "module": "/users/syncData",
                "merchantId": merchant_id,
                "accessToken": user_data.get('token'),
                "accessId": user_data.get('id'),
                "domainId": "0",
                "walletIsAdmin": ""
            }
            
            try:
                response = await async_net.post_json(api_endpoint, payload, cookies=cookies, proxy=self.proxy_ip)
            except Exception:
                user_data = await loop.run_in_executor(None, auth_module.login, self.sync_session, api_endpoint, username, password, merchant_id)
                io_manager_module.save_session(username, url, self.sync_session.cookies, user_data)
                cookies = self.sync_session.cookies.get_dict()
                response = await async_net.post_json(api_endpoint, payload, cookies=cookies, proxy=self.proxy_ip)

            self.db_queue.put(("UPDATE t SET status='active', failure_count=0, retest_count=0, username=? WHERE url=?", (username, url)))
            await self._process_response_data_async(response, url, merchant_name, task_start_time)

        except Exception as e:
            await self._handle_site_error_async(e, url, html, task_start_time)

    def _login_flow_sync(self, url, api_endpoint, username, password, merchant_id):
        try:
            return auth_module.login(self.sync_session, api_endpoint, username, password, merchant_id)
        except Exception as e:
            for alt_user, alt_pwd in self.all_credentials:
                if alt_user == username: continue
                try:
                    user_data = auth_module.login(self.sync_session, api_endpoint, alt_user, alt_pwd, merchant_id)
                    if user_data: return user_data
                except: pass
            raise e

    async def _process_response_data_async(self, response, url, merchant_name, start_time):
        raw_bonuses = response.get('data', {})
        bonuses = []
        for key in ['bonus', 'promotions']:
            val = raw_bonuses.get(key, [])
            if isinstance(val, list): bonuses += val
            elif isinstance(val, dict): bonuses.append(val)
        
        site_bonus_count = 0
        site_new_bonuses = 0
        expiring_soon = False
        
        for b in bonuses:
            normalized = models_module.normalize_keys(b)
            if filter_module.should_filter_bonus(normalized): continue
            
            site_bonus_count += 1
            pv = filter_module.calculate_perceived_value(normalized)
            exp = filter_module.extract_expiration(str(normalized.get('name','')) + str(normalized.get('claimcondition','')))
            fingerprint = filter_module.generate_fingerprint(normalized)
            
            if exp and (exp - datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=10)))).total_seconds() < 172800:
                expiring_soon = True
            
            is_new = await self._check_deduplication_async(normalized, merchant_name, url, fingerprint, pv, exp)
            if is_new: site_new_bonuses += 1
            
            # Queue the real-time CSV append
            row_data = models_module.map_bonus_to_row(normalized, url, merchant_name, pv, 1)
            self.csv_queue.put(row_data)
            
            # High Value Export
            if filter_module.is_high_value(normalized):
                self.csv_queue.put((row_data, 'data/highvalue.csv'))

        with self.locks['stats']:
            self.shared_stats['total_bonuses'] += site_bonus_count
            self.shared_stats['new_bonuses'] += site_new_bonuses
            self.shared_stats['successes'] += 1
            cur_tot, cur_new, cur_suc = self.shared_stats['total_bonuses'], self.shared_stats['new_bonuses'], self.shared_stats['successes']
        
        elapsed = time.perf_counter() - start_time
        with self.locks['index']:
            self.shared_stats['index'] += 1
            cur_idx = self.shared_stats['index']

        import ui as user_interface_module
        user_interface_module.update_dashboard({
            'index': cur_idx, 'wid': str(self.worker_id), 'nw': str(self.num_workers),
            'successes': cur_suc, 'failures': self.shared_stats['failures'],
            'total_bonuses': cur_tot, 'total_new_bonuses': cur_new,
            'site_bonuses_gt_zero': site_bonus_count,
            'site_new_bonuses': site_new_bonuses,
            'site_url': url, 'status_message': '✅', 'N': self.total_task_count,
            'elapsed': elapsed, 'is_expiring': expiring_soon, 'ip_score': self.ip_reputation
        })

    async def _check_deduplication_async(self, bonus, merchant_name, url, fingerprint, pv, expiration_date):
        import main
        loop = asyncio.get_running_loop()
        result = await loop.run_in_executor(None, main.process_deduplication, bonus, merchant_name, url, fingerprint, pv, expiration_date)
        return result is None

    async def _handle_site_error_async(self, e, url, html, start_time):
        with self.locks['stats']:
            self.shared_stats['failures'] += 1
            cur_fail = self.shared_stats['failures']
        
        elapsed = time.perf_counter() - start_time
        err_str = str(e)
        code = 301
        if isinstance(e, requests.exceptions.HTTPError): code = e.response.status_code
        elif "get_merchant_details" in err_str or "Missing MERCHANT" in err_str: code = 201
        elif "Captcha" in err_str or "bot" in err_str.lower(): code = 202
        elif "Failed to resolve" in err_str or "gaierror" in err_str: code = 102
        elif "Timeout" in err_str: code = 104
        elif "Connection" in err_str: code = 101
        elif "403" in err_str: code = 403
        
        if code in [101, 102, 103, 104, 403]:
            network_module.mark_proxy_burned(self.proxy_ip)
        
        io_manager_module.log_error(f"E{code}", url, err_str)
        import main
        await asyncio.get_running_loop().run_in_executor(None, main.handle_scrape_failure, url, [c[0] for c in self.all_credentials], self.db_queue)

        with self.locks['index']:
            self.shared_stats['index'] += 1
            cur_idx = self.shared_stats['index']

        import ui as user_interface_module
        user_interface_module.update_dashboard({
            'index': cur_idx, 'wid': str(self.worker_id), 'nw': str(self.num_workers),
            'successes': self.shared_stats['successes'], 'failures': cur_fail,
            'total_bonuses': self.shared_stats['total_bonuses'], 'total_new_bonuses': self.shared_stats['new_bonuses'],
            'site_url': url, 'status_message': f'E{code}', 'N': self.total_task_count,
            'elapsed': elapsed, 'ip_score': self.ip_reputation, 'error_details': err_str
        })

    async def _update_progress_exhausted_async(self):
        with self.locks['index']:
            self.shared_stats['index'] += 1
            cur_idx = self.shared_stats['index']
        import ui as user_interface_module
        user_interface_module.update_dashboard({
            'index': cur_idx, 'wid': str(self.worker_id), 'nw': str(self.num_workers),
            'successes': self.shared_stats['successes'], 'failures': self.shared_stats['failures'],
            'total_bonuses': self.shared_stats['total_bonuses'], 'site_url': 'PROXY_ERROR',
            'status_message': 'E102', 'N': self.total_task_count, 'ip_score': self.ip_reputation
        })
