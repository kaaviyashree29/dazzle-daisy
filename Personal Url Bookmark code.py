import pyperclip

print("----- WELCOME TO YOUR PERSONAL URL BOOKMARKER -----")

while True:
    print("\nWhich website URL do you want to copy?")
    print("1. Google")
    print("2. YouTube")
    print("3. GitHub")
    print("4. Exit Program")
    
    choice = input("Enter your choice (1-4): ")
    
    if choice == '1':
        url = "https://www.google.com"
        pyperclip.copy(url)
        print("-> Google URL copied to clipboard!")
        
    elif choice == '2':
        url = "https://www.youtube.com"
        pyperclip.copy(url)
        print("-> YouTube URL copied to clipboard!")
        
    elif choice == '3':
        url = "https://github.com"
        pyperclip.copy(url)
        print("-> GitHub URL copied to clipboard!")
        
    elif choice == '4':
        print("Exiting bookmarker !! Goodbye!")
        break
        
    else:
        print("Invalid choice! Please enter a number between 1 and 4.")
