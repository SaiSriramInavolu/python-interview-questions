sentence = input("Enter a String : ")
def is_palindrome(string : str) -> bool:
    string = string.lower()
    return string == string[::-1]

def is_palindrome2(word: str) -> bool:
    length = len(word)
    for i, char in enumerate(word):
        if char != word[length - 1 - i]:
            return False
        if i >= length // 2:
            break
    return True

print(is_palindrome2(sentence))


def reverse_number(n):
    rev = 0
    while n > 0:
        digit = n % 10      # get last digit
        rev = rev * 10 + digit
        n //= 10            # remove last digit
    return rev

print(reverse_number(12345))  # Output: 54321
