# parallel.py

import time
from multiprocessing import Process, Queue, cpu_count

def partial_sum(start, end, queue):
    total = 0
    for i in range(start, end + 1):
        total += i
    queue.put(total)

def parallel_sum(n):
    processes = []
    queue = Queue()
    num_processes = cpu_count()

    chunk_size = n // num_processes

    for i in range(num_processes):
        start = i * chunk_size + 1
        end = (i + 1) * chunk_size if i != num_processes - 1 else n
        
        p = Process(target=partial_sum, args=(start, end, queue))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    total = 0
    while not queue.empty():
        total += queue.get()

    return total

if __name__ == "__main__":
    n = 100_000_000  # ubah sesuai kebutuhan

    print("=== Parallel Program (Parallel Computing) ===")
    print("Using", cpu_count(), "CPU cores")

    start_time = time.time()
    result = parallel_sum(n)
    end_time = time.time()

    print("Final Sum:", result)
    print("Execution Time:", end_time - start_time, "seconds")