import time
import random
import matplotlib.pyplot as plt
from heapsort_algorithms import basic_heapsort, priority_queue_heapsort


def run_size_analysis():
    N = 100
    sizes = [N, N**2, N**3]
    results_basic = {}
    results_pq = {}

    print("Завдання 1 і 2: Аналіз 'Час vs. Розмір'")
    print("-" * 60)
    print(f"{'Розмір':<15} {'Basic Heapsort (с)':<20} {'PQ Heapsort (с)':<20}")
    print("-" * 60)

    for size in sizes:
        data = [random.randint(0, 10000) for _ in range(size)]

        start = time.perf_counter()
        basic_heapsort(data.copy())
        end = time.perf_counter()
        time_basic = end - start
        results_basic[size] = time_basic

        start = time.perf_counter()
        priority_queue_heapsort(data.copy())
        end = time.perf_counter()
        time_pq = end - start
        results_pq[size] = time_pq

        print(f"{size:<15} {time_basic:<20.6f} {time_pq:<20.6f}")

    print("-" * 60)

    plt.figure(figsize=(10, 6))
    plt.plot(list(results_basic.keys()), list(results_basic.values()), 
             marker='o', label='Basic Heapsort', linewidth=2)
    plt.plot(list(results_pq.keys()), list(results_pq.values()), 
             marker='s', label='Priority Queue Heapsort', linewidth=2)
    plt.xscale('log')
    plt.xlabel('Розмір масиву')
    plt.ylabel('Час виконання (секунди)')
    plt.title('Завдання 1 і 2: Час виконання vs. Розмір масиву')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    run_size_analysis()

