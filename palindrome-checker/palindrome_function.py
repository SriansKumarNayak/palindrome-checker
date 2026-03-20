print("=== Palindrome Checker ===")

def palindrome():
    word = input("Enter the word you want to check: ")
    revword = word[::-1]
    if word == revword:
        print(f"The word {word} is palindrome")
    else:
        print(f"The word {word} is not palindrome")

while True:
    palindrome()
    while True:
        choice = input("Do you want to continue checking (YES/NO): ").lower()
        if choice == 'yes':
            break
        elif choice == 'no':
            print("Thank You!")
            exit()
        else:
            print("Please enter 'YES' or 'NO'.")