
import sqlite3
import time
import os
import db
import filter

def performance_test():
    db_path = "data/performance.db"
    original_C = db.C
    db.C = lambda: sqlite3.connect(db_path)
    db.I()
    
    print("Inserting 5000 URLs...")
    urls = [f"http://site-{i}.com" for i in range(5000)]
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.executemany("INSERT INTO t (u, status) VALUES (?, 'active')", [(u,) for u in urls])
    conn.commit()
        
    print("Inserting 20000 bonus records...")
    cursor.executemany("INSERT INTO b (uid, u, pv) VALUES (?, ?, ?)", 
                       [(f"b-{i}", urls[i % 5000], i % 100) for i in range(20000)])
    conn.commit()
    conn.close()
        
    print("Measuring Priority Query Time...")
    start = time.perf_counter()
    prio = filter.g_up()
    end = time.perf_counter()
    
    print(f"Query took {end - start:.4f} seconds for {len(prio)} URLs.")
    
    if (end - start) < 0.5:
        print("✅ Performance is acceptable (< 0.5s).")
    else:
        print("⚠️ Performance might be an issue (> 0.5s). Consider indexing.")

    db.C = original_C
    if os.path.exists(db_path):
        os.remove(db_path)

if __name__ == "__main__":
    performance_test()
