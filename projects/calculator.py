# Stage 2: Add multiply & divide
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Div by 0!"
    return x / y

if __name__ == "__main__":
    print("Calculator Loaded with Multi/Div.")
    print("6 * 7 =", multiply(6, 7))
    print("8 / 2 =", divide(8, 2))
