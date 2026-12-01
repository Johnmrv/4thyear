def rev_string(text):
    return text[::-1]

def c_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

def is_pal(text):
    clean = text.lower()
    return clean == rev_string(clean)








