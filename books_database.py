import sqlite3

# Connect to database
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT UNIQUE,
    author TEXT,
    year INTEGER,
    availability TEXT
)
""")
conn.commit()


def add_book():
    title=input("Enter Book title: ")
    author=input("Enter Book Author: ")
    while True:
        try:
         year=int(input("Enter the year: "))
         if 1600<year<2027:
             break
        except ValueError:
            print("Invalid year try again! ")
    try:
        cursor.execute(
            "INSERT INTO books(title, author, year, availability) VALUES(?,?,?,?)",
            (title, author, year, "Available")
        )
        conn.commit()
        print("Book added successfully.")
    except sqlite3.IntegrityError:
        print("Book title already exists.")


def view_books():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    if not books:
        print("No book found.")
    else:
        print("\nID | Title | Author | Year | Availabity")
        print("-" * 45)
        for book in books:
            print(book)


def search_book(title):
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + title+ '%',))
    books = cursor.fetchall()

    if books:
        for s in books:
            print(s)
    else:
        print("Book not found.")


def borrow_book():
    title=input("Enter book title: ")
    cursor.execute("SELECT availability from books where title=?",(title,))
    book=cursor.fetchone()
    if book is None:
        print("Book not found")
    elif book[0]=="Borrowed":
        print("Book is already borrowed.")
    else:
        cursor.execute("UPDATE books SET availability=?WHERE title=?",("Borrowed",title))
        conn.commit()
        print("Book borrowed succesfully.")
    
    

def return_book():
    title=input("Enter book title: ")
    cursor.execute("SELECT availability FROM books WHETE title=?",(title,))
    book=cursor.fetchone()
    if book is None: 
        print("Book not found")
    elif book[0]=="Available":
        print("Book is already available")
    else:
        cursor.execute("UPDATE books SET availability=?WHERE title =?",("Available",title))
        conn.commit()
        print("Book returned succesfully.")
