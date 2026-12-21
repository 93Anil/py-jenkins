
# Addition function
def add(num1, num2):
    return num1 + num2


# Run interactive program only when executed directly
if __name__ == "__main__":

    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    sum_result = add(num1, num2)

    print("The sum is:", sum_result)
