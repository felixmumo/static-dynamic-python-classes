#class books
class Books:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def get_info(self):
        return f"{self.title} by {self.author}, published in {self.year}"
# Example usage
book_title = input("Enter the book's title: ")
book_author = input("Enter the book's author: ")
book_year = int(input("Enter the book's publication year: "))
book = Books(book_title, book_author, book_year)
print(book.get_info())
book2 = Books("To Kill a Mockingbird", "Harper Lee", 1960)
print(book2.get_info())
