import Library
if __name__ == "__main__":
    # Простое использование
    library = Library.Library()
    library.add_book("1984", "Джордж Оруэлл")
    library.add_book("Мастер и Маргарита", "Михаил Булгаков")
    library.show_books()
    print(library.find_book("1984"))