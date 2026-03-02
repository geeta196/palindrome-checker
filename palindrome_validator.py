def is_palindrome(text: str) -> bool:
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


sentence = input("Enter text: ")

if is_palindrome(sentence):
    print("Palindrome")
else:
    print("Not a Palindrome")