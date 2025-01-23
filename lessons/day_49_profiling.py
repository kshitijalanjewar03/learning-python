# Profiling
import cProfile
def slow_func():
    total = 0
    for i in range(100000):
        total += i
    return total
cProfile.run("slow_func()")
