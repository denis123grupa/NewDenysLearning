
class Publication:
    def __init__(self, title, year):
        self.title = title
        self.year = year

    def __str__(self):
        return f"Title {self.title}, year {self.year}"


class Book(Publication):
    def __init__(self, title, year, author, pages):
        super().__init__(title, year)
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{super().__str__()}, author {self.author}, pages {self.pages}"


class Library:
    def __init__(self, name):
        self.name = name
        self.books = {}

    def add_book(self, book):
        self.books[book.title] = book

    def find_book(self, title):
        return self.books.get(title)

    def remove_book(self, title):
        book = self.find_book(title)
        if book is not None:
            del self.books[title]

    def __str__(self):
        result = f"Library: {self.name}\n"

        for book in self.books.values():
            result += str(book) + "\n"

        return result


book1 = Book('1984', 1949, 'George Orwell', 328)
book2 = Book('Dune', 1965, 'Frank Herbert', 688)
book3 = Book('The Hobbit', 1937, 'J.R.R. Tolkien', 310)

library = Library('My Library')

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

print(library)

assert str(library.find_book('1984')) == str(book1)
assert library.find_book('Unknown') is None
assert isinstance(library.find_book('Dune'), Book)

library.remove_book('Dune')

print(library)

library.remove_book('Dune')
