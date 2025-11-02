import warnings

try:
    print("Виконалось")
except:
    print("Не виконалось")
else:
    print("Без помилок")
finally:
    print("Кінець конструкції")


class MyException(BaseException):
    def __str__(self):
        return "Custom Exception Error"


print("Warning:")

class MyWarning(Warning):
    def __str__(self):
        return "My Warning"


warnings.simplefilter("once", MyWarning)

warnings.warn("Тут може бути помилка V", MyWarning)
warnings.warn("Тут може бути помилка V", MyWarning)
warnings.warn("Тут може бути помилка V", Warning)
warnings.warn("Тут може бути помилка V", Warning)

a = input("Введіть значення: ")

if a == "1231":
    warnings.warn(MyWarning(), MyWarning)  # викликає попередження
elif a == "qweqwe":
    raise MyException()  # викликає виняток
else:
    print("Все добре ")