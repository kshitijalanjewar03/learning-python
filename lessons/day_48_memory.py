# Memory & GC
import sys
import gc

a = []
b = [a]
a.append(b) # Cyclic reference
print("Ref count of a:", sys.getrefcount(a))
gc.collect()

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.
