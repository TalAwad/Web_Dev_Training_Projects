def isAnagram(s, t):
    return sorted(s) == sorted(t)

# User inputs
s = input("Enter string s: ").strip()
t = input("Enter string t: ").strip()

# Check anagram
result = isAnagram(s, t)
print("True, they are anagrams! " if result else "Nah, not anagrams ")
