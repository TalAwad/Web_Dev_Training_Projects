def isPalindrome(s: str) -> bool:
    cleaned = ""
    for char in s:
        if char.isalnum():
            cleaned += char.lower()
    return cleaned == cleaned[::-1]

# Ask the user for input
user_input = input("Enter a string to check if it's a palindrome: ")

# Run the check
result = isPalindrome(user_input)

# Show the result
if result:
    print("Yup! It's a palindrome!")
else:
    print("Nope, not a palindrome. Try again!")
