import Rectangle
if __name__ == "__main__":
    # Создаем объект прямоугольника
    rect = Rectangle.Rectangle(5, 3)

    # Тестируем методы
    print("Площадь:", rect.area())  # Вывод: Площадь: 15
    print("Периметр:", rect.perimeter())  # Вывод: Периметр: 16

    # Дополнительные примеры
    rect2 = Rectangle.Rectangle(10, 2)
    print("Площадь:", rect2.area())  # Вывод: Площадь: 20
    print("Периметр:", rect2.perimeter())  # Вывод: Периметр: 24