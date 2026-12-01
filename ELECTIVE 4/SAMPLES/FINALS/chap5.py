try:
    open("sample.txt", "r")
except FileNotFoundError:
    print("File not FOund!")
