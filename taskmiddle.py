import Student



# Пример использования из задания
if __name__ == "__main__":
    # Простая демонстрация
    students = []

    # Добавляем учеников
    student1 = Student.Student("Иван")
    student1.add_grade(4)
    student1.add_grade(5)
    students.append(student1)

    student2 = Student.Student("Мария")
    student2.add_grade(5)
    student2.add_grade(5)
    student2.add_grade(4)
    students.append(student2)

    # Показываем всех учеников
    print("Список всех учеников:")
    for student in students:
        print(student)