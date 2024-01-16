# Stage 1: Basic generator
import random
import string
def gen_pass(length=8):
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))
if __name__ == "__main__":
    print(gen_pass())
