from sum_lib import get_args, sum_elements, print_summary
import numpy as np
from time import time

def main():
    args = get_args("Suma Secuencial")
    arr = np.random.rand(args.complexity)
    
    start = time()
    result = sum_elements(arr)
    elapsed = time() - start
    
    print_summary("Secuencial", 1, args.complexity, result, elapsed)

if __name__ == "__main__":
    main()