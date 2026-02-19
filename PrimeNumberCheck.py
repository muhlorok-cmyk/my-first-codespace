# Get input from the user
number = int(input("Enter a number to check if it's prime: "))

# Handle edge cases
if number < 2:
    print(f"{number} is not a prime number.")
else:
    is_prime = True
    
    # Check if the number has any divisors from 2 to its square root
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break
    
    # Print the result
    if is_prime:
        print(f"{number} is a prime number.")
    else:
        print(f"{number} is not a prime number.")