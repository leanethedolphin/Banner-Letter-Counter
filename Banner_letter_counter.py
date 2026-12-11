
string = input("Enter the words\n")
string = string.upper()

alphabets = {}

for letter in string:
    if letter not in alphabets:
        alphabets[letter] = 1
    else:
        alphabets[letter] += 1

for key, value in alphabets.items():
    print(key, value)

input("Press Enter to Exit")
