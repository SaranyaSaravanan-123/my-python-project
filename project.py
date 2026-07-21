# Simple Library Project for Beginners

def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    
    with open("library.txt", "a") as file:
        file.write(f"{title} by {author}\n")
    print(" Book added successfully!")

def view_books():
    print("\n--- Books in Library ---")
    try:
        with open("library.txt", "r") as file:
            books = file.readlines()
            
        if not books:
            print("The library is empty.")
        else:
            for book in books:
                print("- " + book.strip())
    except FileNotFoundError:
        print("No books added yet. The library file does not exist.")

def main():
    while True:
        print("\n=== LIBRARY MENU ===")
        print("1. Add a Book")
        print("2. View All Books")
        print("3. Exit Program")
        
        choice = input("Choose an option (1-3): ")
        
        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please type 1, 2, or 3.")

if __name__ == "__main__":
    main()