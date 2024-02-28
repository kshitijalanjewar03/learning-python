# Collections
from collections import Counter, defaultdict
words = ["apple", "banana", "apple"]
print("Word count:", Counter(words))
d = defaultdict(int)
d["a"] += 5
print("Default dict:", d["a"])
