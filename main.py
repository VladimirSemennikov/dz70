"""Задача 1: Обработка деления на ноль
Напишите функцию, которая принимает два числа и возвращает результат их деления.
Если второе число равно нулю, функция должна вызывать исключение и возвращать сообщение об ошибке.
"""
# def zero(x,y):
#     if y == 0:
#         raise ZeroDivisionError("Деление на 0 запрещено!")
#     return x / y
# try:
#     result = zero(11, 0)
#     print(result)
# except ZeroDivisionError as e:
#     print(e)
"""
Задача 2: Проверка ввода пользователя
Напишите программу, которая запрашивает у пользователя ввод целого числа. Если пользователь 
введет что-то, что не может быть преобразовано в целое число, программа должна обрабатывать это 
исключение и запрашивать повторный ввод.
"""
# while True:
#     try:
#         number = int(input("Введите число: "))
#         break
#     except ValueError:
#         print("Ошибка: введено не целое число. Пожалуйста, попробуйте еще раз.")
"""
Задача 3: Чтение файла
Напишите функцию, которая открывает файл и читает его содержимое. Если файл не существует, 
функция должна обрабатывать исключение и выводить сообщение об ошибке.
"""

# try:
#     x = open("text.txt")
#     print(x)
# except Exception as error:
#     print(f"Возникла ошибка: {error}, {type(error)}")
"""
Задача 4: Проверка списка
Напишите функцию, которая принимает список и индекс. Функция должна возвращать элемент списка 
по указанному индексу. Если индекс выходит за пределы списка, функция должна обрабатывать 
исключение и возвращать сообщение об ошибке.
"""
#
# def get_element(my_list, index):
#     try:
#         return my_list[index]
#     except IndexError:
#         return f"Ошибка: индекс {index} выходит за пределы списка."
#
# sample_list = [10, 20, 30, 40, 50]
# print(get_element(sample_list, 2))
# print(get_element(sample_list, 5))


"""
Задача 5: Конвертация строк в числа
Напишите функцию, которая принимает список строк и пытается преобразовать каждую строку в число. 
Если строка не может быть преобразована, функция должна игнорировать эту строку и продолжать 
обработку остальных.
"""
# def convert_strings_to_numbers(string_list):
#     numbers = []
#     for string in string_list:
#         try:
#             number = int(string)
#             numbers.append(number)
#         except ValueError:
#             continue
#     return numbers
#
# sample_strings = ["10", "20.5", "abc", "42", "3.14", "ssdf"]
# result = convert_strings_to_numbers(sample_strings)
# print(result)

"""
Задача 6: Валидация данных в классе
Создайте класс Person, который будет иметь атрибуты name и age. Если имя пустое или возраст 
отрицательный, должно вызываться соответствующее исключение.
"""
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         if not name:
#             raise ValueError("Имя не может быть пустым.")
#
#         if age < 0:
#             raise ValueError("Возраст не может быть отрицательным.")
#
# try:
#     person1 = Person("Alice", 30)
#     print(f"Создан человек: {person1.name}, возраст: {person1.age}")
#     person2 = Person("", 25)
# except ValueError as e:
#     print(e)
# try:
#     person3 = Person("Bob", -5)
# except ValueError as e:
#     print(e)

"""
Задача 7: Исключение для класса
Создайте класс BankAccount, который будет содержать методы для пополнения и снятия средств. 
Если пользователь попытается снять больше средств, чем на счете, должно 
вызываться исключение ValueError."""

# class BankAccount:
#     def __init__(self, balance=0):
#         self.balance = balance
#         if balance < 0:
#             raise ValueError("Начальный баланс не может быть отрицательным.")
#
#     def deposit(self, amount):                              #Метод для пополнения счета.
#         self.balance += amount
#         if amount <= 0:
#             raise ValueError("Сумма пополнения должна быть положительной.")
#         print(f"Пополнение на {amount}. Текущий баланс: {self.balance}")
#
#     def withdraw(self, amount):                             #Метод для снятия средств со счета
#         if amount > self.balance:
#             raise ValueError("Недостаточно средств на счете.")
#         if amount <= 0:
#             raise ValueError("Сумма снятия должна быть положительной.")
#         self.balance -= amount
#         print(f"Снятие {amount}. Текущий баланс: {self.balance}")
#
# # Пример использования класса
# try:
#     account = BankAccount(100)  # Создаем счет с начальными 100 единицами
#     account.deposit(50)          # Пополняем счет на 50
#     account.withdraw(30)         # Снимаем 30
#     account.withdraw(150)        # Пытаемся снять 150, что вызовет исключение
# except ValueError as e:
#     print(e)
