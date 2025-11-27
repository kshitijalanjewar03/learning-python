# Heapq and Bisect
import heapq
import bisect

data = [5, 1, 3, 9]
heapq.heapify(data)
print("Min:", heapq.heappop(data))

arr = [1, 3, 5, 7]
bisect.insort(arr, 4)
print("Bisected list:", arr)

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.
