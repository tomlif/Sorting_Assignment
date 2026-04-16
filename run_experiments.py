import argparse
import time
import random
import statistics
import matplotlib.pyplot as plt

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0
        
        while i < len(L) and j < len(R):
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

def quick_sort(arr):
    _quick_sort(arr, 0, len(arr) - 1)

def _quick_sort(arr, low, high):
    if low < high:
        pi = _partition(arr, low, high)
        _quick_sort(arr, low, pi - 1)
        _quick_sort(arr, pi + 1, high)

def _partition(arr, low, high):
    mid = (low + high) // 2
    
    if arr[low] > arr[mid]:
        arr[low], arr[mid] = arr[mid], arr[low]
    if arr[low] > arr[high]:
        arr[low], arr[high] = arr[high], arr[low]
    if arr[mid] > arr[high]:
        arr[mid], arr[high] = arr[high], arr[mid]
    
    pivot = arr[mid]
    arr[mid], arr[high - 1] = arr[high - 1], arr[mid]
    p_idx = high - 1
    
    i = low
    j = high - 1
    
    while True:
        i += 1
        while i < p_idx and arr[i] < pivot:
            i += 1
        
        j -= 1
        while j > low and arr[j] > pivot:
            j -= 1
        
        if i >= j:
            break
        
        arr[i], arr[j] = arr[j], arr[i]
    
    arr[i], arr[p_idx] = arr[p_idx], arr[i]
    return i

def get_data(n, exp_type):
    if exp_type == 0:
        return [random.randint(0, 100000) for _ in range(n)]
    
    noise_level = 5 if exp_type == 1 else 20
    res_arr = list(range(n))
    num_swaps = int(n * (noise_level / 100.0))
    
    if num_swaps > 0:
        inds = list(range(n))
        random.shuffle(inds)
        for i in range(0, min(num_swaps * 2, n - 1), 2):
            if i + 1 < n:
                res_arr[inds[i]], res_arr[inds[i + 1]] = res_arr[inds[i + 1]], res_arr[inds[i]]
    return res_arr

def run_tests(algos, arr_sizes, exp, num_reps):
    algo_names = {1: "Bubble Sort", 4: "Merge Sort", 5: "Quick Sort"}
    funcs = {1: bubble_sort, 4: merge_sort, 5: quick_sort}
    
    stats = {}
    for a in algos:
        stats[a] = {}
        for s in arr_sizes:
            stats[a][s] = {'avg': 0.0, 'std': 0.0}

    print(f"\nExperiment type {exp} started\n")

    for s in arr_sizes:
        print(f"Testing size: {s}")
        data_copies = []
        for _ in range(num_reps):
            data_copies.append(get_data(s, exp))
        
        for a in algos:
            times_list = []
            for rep in range(num_reps):
                current_arr = data_copies[rep].copy()
                t1 = time.perf_counter()
                funcs[a](current_arr)
                t2 = time.perf_counter()
                times_list.append(t2 - t1)
                
            avg_val = statistics.mean(times_list)
            std_val = statistics.stdev(times_list) if num_reps > 1 else 0.0
            stats[a][s]['avg'] = avg_val
            stats[a][s]['std'] = std_val
            print(f"  {algo_names[a]}: {avg_val:.4f}s")
    return stats

def create_plot(stats, sizes, exp, out_name):
    algo_names = {1: "Bubble Sort", 4: "Merge Sort", 5: "Quick Sort"}
    plt.figure(figsize=(10, 6))
    
    for a in stats:
        y_means = []
        y_stds = []
        for s in sizes:
            y_means.append(stats[a][s]['avg'])
            y_stds.append(stats[a][s]['std'])
        
        plt.plot(sizes, y_means, label=algo_names[a], marker='o')
        
        bottom_err = [max(0, m - s) for m, s in zip(y_means, y_stds)]
        top_err = [m + s for m, s in zip(y_means, y_stds)]
        plt.fill_between(sizes, bottom_err, top_err, alpha=0.2)
    
    if exp == 0:
        plt.title("Random Arrays")
    elif exp == 1:
        plt.title("Nearly Sorted (5% Noise)")
    else:
        plt.title("Nearly Sorted (20% Noise)")
        
    plt.xlabel('Array Size')
    plt.ylabel('Time (sec)')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    
    plt.savefig(out_name, bbox_inches='tight')
    print(f"\nImage saved to {out_name}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('-a', '--algorithms', nargs='+', type=int, required=True)
    parser.add_argument('-s', '--sizes', nargs='+', type=int, required=True)
    parser.add_argument('-e', '--experiment', type=int, default=0)
    parser.add_argument('-r', '--repetitions', type=int, default=5)
    
    args = parser.parse_args()
    sizes_sorted = sorted(args.sizes)
    
    if args.experiment == 0:
        out_file = "result1.png"
    else:
        out_file = "result2.png"
    
    final_stats = run_tests(args.algorithms, sizes_sorted, args.experiment, args.repetitions)
    create_plot(final_stats, sizes_sorted, args.experiment, out_file)

if __name__ == "__main__":
    main()