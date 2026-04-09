from sum_lib import get_args, sum_elements, print_summary
import numpy as np
from multiprocessing import Pool
from time import time

def main():
    args = get_args("Suma Paralela con multiprocessing.Pool")
    arr = np.random.rand(args.complexity)
    
    # Dividir el trabajo
    chunks = np.array_split(arr, args.workers)
    
    start = time()
    with Pool(processes=args.workers) as pool:
        results = pool.map(sum_elements, chunks)
    
    final_result = sum(results)
    elapsed = time() - start
    
    print_summary("Multiprocessing Pool", args.workers, args.complexity, final_result, elapsed)

if __name__ == "__main__":
    main()