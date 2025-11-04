def arrayStringsAreEqual(word1, word2):
    return "".join(word1) == "".join(word2)

# Function to get user input and convert it to list of strings
def get_user_input(prompt):
    user_input = input(prompt)
    # Split by spaces to get list of strings
    return user_input.strip().split()

# two word arrays from user
word1 = get_user_input("Enter first list of strings (space-separated): ")
word2 = get_user_input("Enter second list of strings (space-separated): ")

# Run the test
result = arrayStringsAreEqual(word1, word2)
print(f"Result: word1 = {word1}, word2 = {word2} => {result}")
