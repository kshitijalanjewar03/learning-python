# Exceptions
try:
    res = 10 / 0
except ZeroDivisionError as e:
    print("Caught error:", e)
finally:
    print("Clean up code run")

# Refactored for better style compliance (PEP 8)
