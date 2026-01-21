import os
import csv
import sys

# Add project root to path
sys.path.append(os.getcwd())

import io_manager as io
import models as md

def bundle():
    print("Bundling temporary CSV files into data/bonuses.csv...")
    
    # Ensure master file exists with headers
    if not os.path.exists('data/bonuses.csv'):
        io.ci(md.H)
        print("Created new data/bonuses.csv")
    
    count = 0
    files = [f for f in os.listdir('data') if f.startswith('tmp_') and f.endswith('.csv')]
    
    for f_name in files:
        f_path = os.path.join('data', f_name)
        try:
            with open(f_path, 'r', encoding='utf-8') as f_in:
                reader = csv.DictReader(f_in)
                # Check if file has content (rows)
                for row in reader:
                    io.ca(md.H, row)
                    count += 1
            print(f"Merged {f_name}")
            os.remove(f_path)
        except Exception as e:
            print(f"Error processing {f_name}: {e}")
            
    print(f"Done. Recovered {count} bonus records.")

if __name__ == "__main__":
    bundle()
