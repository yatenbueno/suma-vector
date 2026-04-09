from sum_lib import get_args, sum_elements, print_summary
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from time import time

def main():
    args = get_args("Suma con ProcessPoolExecutor")
    arr = np.random.rand(args.complexity)
    chunks = np.array_split(arr, args.workers)
    
    start = time()
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        results = list(executor.map(sum_elements, chunks))
    
    final_result = sum(results)
    elapsed = time() - start
    
    print_summary("ProcessPoolExecutor", args.workers, args.complexity, final_result, elapsed)

if __name__ == "__main__":
    main()