def is_palindrome(text: str) -> bool:
    text = text.lower()
    return text == text[::-1]


word = input("Enter a string: ")

if is_palindrome(word):
    print("Palindrome")
else:
    print("Not a Palindrome")