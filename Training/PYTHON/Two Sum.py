def twoSum(nums, target):
    num_map = {}  # num -> index

    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i

    return []  # just in case, but problem guarantees one solution

# Get user input as space separated integers
user_input = input("Enter numbers separated by spaces: ")
nums = list(map(int, user_input.strip().split()))

target = int(input("Enter the target number: "))

result = twoSum(nums, target)

if result:
    print(f"Indices of the two numbers that add up to {target} : {result}")
else:
    print("No solution found!")
