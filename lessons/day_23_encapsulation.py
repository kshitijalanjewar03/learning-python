# Encapsulation
class SecretSafe:
    def __init__(self):
        self.__secret = "Secret Code"
    def get_secret(self):
        return self.__secret
safe = SecretSafe()
print("Secret:", safe.get_secret())
