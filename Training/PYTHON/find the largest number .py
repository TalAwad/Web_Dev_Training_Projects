# Ask user to enter numbers separated by spaces
user_input = input("Enter numbers separated by spaces: ")

# Split the input into a list of strings then convert each to an integer
numbers = [int(num) for num in user_input.split()]

# Start by assuming the first number is the largest
largest = numbers[0]

# Loop through the rest to find the largest
for num in numbers[1:]:
    if num > largest:
        largest = num


print(f"The largest number is: {largest}")
