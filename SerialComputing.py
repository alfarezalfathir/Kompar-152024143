# sequential.py

import time

def sequential_sum(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

if __name__ == "__main__":
    n = 100_000_000  # ubah sesuai kebutuhan

    print("=== Sequential Program (Serial Computing) ===")
    
    start_time = time.time()
    result = sequential_sum(n)
    end_time = time.time()

    print("Final Sum:", result)
    print("Execution Time:", end_time - start_time, "seconds")