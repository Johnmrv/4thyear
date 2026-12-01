import CS5_Maravilla_string_utils as util

while True:

    try:
        word = input("Enter a word: ").strip()

        if not word.isalpha():
            print("Invalid input, please enter letters only.")
            continue
            
        rev_word = util.rev_string(word)
        v_count = util.c_vowels(word)
        pal = util.is_pal(word)

        print()
        print(f"Reversed word: {rev_word}")
        print(f"Number of vowels: {v_count}")
        if pal:
            print("It is a palindrome.")
            print()
        else:
            print("It is not a palindrome.")
            print()
        break

    except (ValueError, RuntimeError) as e:
        print("Error:", e)




