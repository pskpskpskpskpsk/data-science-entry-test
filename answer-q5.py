def check_divisibility(num, divisor):

    if not isinstance(num, (int, float)) or not isinstance(divisor, (int, float)):
        print("Error: Both num and divisor must be numeric.")
        return False

    if divisor == 0:
        print("Error: Divisor cannot be zero.")
        return False

    return num % divisor == 0

num_1 = 10
divisor_1 = 2
print(f"Is {num_1} divisible by {divisor_1}? {check_divisibility(num_1, divisor_1)}")
print("-" * 30)

num_2 = 7
divisor_2 = 3
print(f"Is {num_2} divisible by {divisor_2}? {check_divisibility(num_2, divisor_2)}")
print("-" * 30)