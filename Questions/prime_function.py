def is_prime(n):
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True

if __name__ == "__main__":
    number = int(input("Enter an integer: "))
    print("Prime" if is_prime(number) else "Not prime")