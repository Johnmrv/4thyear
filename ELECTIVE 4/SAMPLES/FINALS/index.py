while True:
    text = input("Enter text to reverse: ")

    if not text.isalpha():
        print("The text must contain letters only.")
    elif len(text) < 8:
        print("The text must be 8 characters and above.")
    else:
        break

def c_vowel(text):
    vow = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vow:
            count += 1
    return count

def is_pal(text):
    clean = text.lower()
    return clean == clean[::-1]
    
    
    
    
