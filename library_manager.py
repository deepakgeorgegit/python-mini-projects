books = []
def add_book(title,author):
    if not books:
        new_id = 1

    else:
        new_id = books[-1]["id"] + 1
    book = { "title" : title,
             "author" : author,
             "id" : new_id,
             "available" : True,
             "borrower" : None
             }
    books.append(book)
    return book


def view_books():
    return books

def find_book(title):
    for book in books:
        if book["title"] == title:
            return book
    return None

def update_book(id,new_title=None,new_author=None):
    for book in books:
        if book["id"] == id:
            if new_title is not None:
                book["title"] = new_title
            if new_author is not None:
                book["author"] = new_author
            return True
    return False

def remove_book(id):
    for book in books:
        if book["id"] == id:
            books.remove(book)
            return True
    return None
  
def get_title(book):
    return book["title"]

def sort_by_title():
    return sorted(books , key = get_title)

def get_author(book):
    return book["author"]

def sort_by_author():
    return sorted(books , key = get_author)

def menu():
    while True:
        print("Menu :")
        print("1. Add Book")
        print("2. View Books")
        print("3. Find Book")
        print("4. Update Book")
        print("5. Remove Book")
        print("6. Sort by Title")
        print("7. Sort by Author")
        print("8. Exit")
        print("9. Borrow Book")
        choice = input("Chooose an Option: ")
        if choice == "1":
            title = input("type title")
            author = input("type author")
            added = add_book(title,author)
            print(added)

        elif choice == "2":
            view = view_books()
            print(view)

        elif choice == "3":
            title = input("Type in the TITLE")
            found = find_book(title)
            print(found)

        elif choice=="4":
            id_input = input("type the ID to update")
            book_id = int(id_input)
            new_title = input("type the title to update or press enter to skip")
            new_author = input("type the author to update or press enter to skip")

            if new_title == "":
                new_title = None

            if new_author == "":
                new_author = None
            updated = update_book(book_id,new_title,new_author)
            print(updated)

        elif choice =="5":
            id_input = int(input("type the id"))
            book_id = int(id_input)
            removed = remove_book(book_id)
            print(removed)

        elif choice == "6":
            sorted_list = sort_by_title()
            print(sorted_list)

        elif choice == "7":
            sorted_list = sort_by_author()
            print(sorted_list)


        elif choice == "8":
            print("Goodbye !")
            break

        elif choice == "9":
            id_input = input("Enter the book ID to borrow")
            book_id =int(id_input)
            book_to_borrow = None
            for book in books:
              
                if book["id"] == book_id:
                    book_to_borrow = book
                    break
