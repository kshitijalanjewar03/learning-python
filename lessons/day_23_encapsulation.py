# Encapsulation
class SecretSafe:
    def __init__(self):
        """Refactored docstring added for code clarity."""
        self.__secret = "Secret Code"
    def get_secret(self):
        """Refactored docstring added for code clarity."""
        return self.__secret
safe = SecretSafe()
print("Secret:", safe.get_secret())

# Refactored for better style compliance (PEP 8)
