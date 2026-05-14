import argparse
from pathlib import Path
import numpy as np
import mimo
import test


def input_test():
    pass

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Test case")
    parser.add_argument("start", type=int, help="start file number_id")
    parser.add_argument("end", type=int, help="end file number_id")
    args = parser.parse_args()
    print(f"--- Process from test {args.start} to {args.end} ---")
    
    for i in range(args.start, args.end + 1):
        input_path = Path(f"test/input/H_{i}.txt")
        
        if not input_path.exists():
            print(f"Test {i}: Not found file")
            continue
            
        print(f"Process Test {i}...")
    
   