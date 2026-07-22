from books_database import *


print(f"{"="*5}LIBRAURY MANAGEMENT SYSTEM{"="*5}\n")
# menue
print("1. Add Book\n")
print("2. View Books\n")
print("3. Search Book\n")
print("4. Borrow Book\n")
print("5. Return  Book\n")
print("6. Exit\n")

while True:
 choice =input("Enter a number from (1-6): ")
 if choice=="1":
    add_book()
 elif choice=="2":
    view_books()
 elif choice=="3":
    title=input("Enter Book title your looking for: ")
    search_book(title)
 elif choice=="4":
    borrow_book()
 elif choice=="5":
    return_book()
 elif choice=="6":
    conn.close()
    break