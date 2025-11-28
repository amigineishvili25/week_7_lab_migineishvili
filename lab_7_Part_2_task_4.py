# -------------------------------
# Original Code (Factorial)
# -------------------------------
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print("Original factorial(5):", factorial(5))  # Output: 120


# -------------------------------
# Manually Obfuscated Code
# -------------------------------
def q(x):
    if x == 0:
        return 1
    return x * q(x - 1)

print("Obfuscated q(5):", q(5))  # Output: 120

