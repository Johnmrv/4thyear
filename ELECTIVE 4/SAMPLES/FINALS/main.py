from index import text, c_vowel, is_pal

def rev_string(text):
    print(text[::-1])


rev = rev_string(text)
print(f"Vowel count: {c_vowel(text)}")


if is_pal(text):
    print("Is a palindrome")
else:
    print("Is not a palindrome")

