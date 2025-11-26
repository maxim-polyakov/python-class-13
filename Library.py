class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        self.books.append({"title": title, "author": author})

    def show_books(self):
        if not self.books:
            print("В библиотеке нет книг")
            return

        print("\nСписок всех книг:")
        for i, book in enumerate(self.books, 1):
            print(f"{i}. {book['title']} - {book['author']}")

    def find_book(self, title):
        for book in self.books:
            if book["title"].lower() == title.lower():
                return f"Найдена книга: {book['title']} - {book['author']}"
        return f"Книга '{title}' не найдена"