# Main program
while True:

    print("\n===== IMAGE STEGANOGRAPHY =====")
    print("1. Hide a message")
    print("2. Extract a message")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        hide_message()

    elif choice == "2":
        extract_message()

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
