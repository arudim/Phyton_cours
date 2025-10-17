import random
import time
import multiprocessing
#import matplotlib
import plotly.graph_objects as go

# Funkcja merge (łączenie dwóch list)
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Równoległy Merge Sort
def parallel_merge_sort(data, processes):
    if len(data) <= 1:
        return data
    mid = len(data) // 2
    left, right = data[:mid], data[mid:]
    if len(data) > 50000:
        with multiprocessing.Pool(processes) as pool:
            left, right = pool.starmap(parallel_merge_sort, [(left, processes), (right, processes)])
    else:
        left = parallel_merge_sort(left, processes)
        right = parallel_merge_sort(right, processes)
    return merge(left, right)

# Funkcja testowa – mierzy czas sortowania
def test_parallel_sort(n, processes):
    data = [random.randint(0, 1_000_000) for _ in range(n)]
    start = time.time()
    _ = parallel_merge_sort(data, processes)
    end = time.time()
    return end - start


if __name__ == "__main__":
    sizes = [10_000, 50_000, 100_000]
    process_counts = [1, 2, 4]

    results = {}

    for p in process_counts:
        times = []
        for s in sizes:
            t = test_parallel_sort(s, p)
            times.append(t)
            print(f"Procesy: {p}, Dane: {s}, Czas: {t:.4f}s")
        results[p] = times


    fig = go.Figure()

    for p in process_counts:
        fig.add_trace(go.Scatter(
            x=sizes,
            y=results[p],
            mode='lines+markers',
            name=f'{p} procesy',
            line=dict(width=3),
            marker=dict(size=8)
        ))

    fig.update_layout(
        title='Wydajność równoległego Merge Sort',
        xaxis_title='Rozmiar danych',
        yaxis_title='Czas [s]',
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(size=14)
    )

    fig.show()
