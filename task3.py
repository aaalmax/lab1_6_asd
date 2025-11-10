import time
import random
import matplotlib.pyplot as plt
from heapsort_algorithms import basic_heapsort, priority_queue_heapsort


def run_order_analysis():
    size = 10000
    data_random = [random.randint(0, 10000) for _ in range(size)]
    data_sorted = sorted(data_random)
    data_reverse_sorted = sorted(data_random, reverse=True)

    data_types = ['Sorted', 'Random', 'Reverse-Sorted']
    datasets = [data_sorted, data_random, data_reverse_sorted]

    results_order = {'Basic': [], 'PQ': []}

    print("Завдання 3: Аналіз 'Час vs. Порядок Даних'")
    print("-" * 70)
    print(f"{'Тип даних':<20} {'Basic Heapsort (с)':<20} {'PQ Heapsort (с)':<20}")
    print("-" * 70)

    for data_type, dataset in zip(data_types, datasets):
        start = time.perf_counter()
        basic_heapsort(dataset.copy())
        end = time.perf_counter()
        time_basic = end - start
        results_order['Basic'].append(time_basic)

        start = time.perf_counter()
        priority_queue_heapsort(dataset.copy())
        end = time.perf_counter()
        time_pq = end - start
        results_order['PQ'].append(time_pq)

        print(f"{data_type:<20} {time_basic:<20.6f} {time_pq:<20.6f}")

    print("-" * 70)

    x = range(len(data_types))
    width = 0.35

    plt.figure(figsize=(10, 6))
    plt.bar([i - width/2 for i in x], results_order['Basic'], 
            width, label='Basic Heapsort', alpha=0.8)
    plt.bar([i + width/2 for i in x], results_order['PQ'], 
            width, label='Priority Queue Heapsort', alpha=0.8)
    plt.xlabel('Тип даних')
    plt.ylabel('Час виконання (секунди)')
    plt.title('Завдання 3: Час виконання vs. Порядок даних')
    plt.xticks(x, data_types)
    plt.legend()
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    run_order_analysis()


