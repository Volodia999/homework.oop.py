class Wolf:
    def howl(self):
        print("Уууу!")  


class Dog:
    def bark(self):
        print("Гав!")


class Werewolf(Wolf, Dog):
    def transform(self):
        print("Превращение!")


class EatMixin:
    def eat(self):
        print("Сотрудник ест")


class SleepMixin:
    def sleep(self):
        print("Сотрудник спит")


class Worker(EatMixin, SleepMixin):
    def __init__(self, name):
        self.name = name

    def work(self):
        print(f"{self.name} работает")


# ---------- ЗАДАНИЕ 3 ----------

class A:
    def show(self):
        print("Класс A")


class B:
    def show(self):
        print("Класс B")


class C1(A, B):
    def test(self):
        self.show()



class C2(B, A):
    def test(self):
        self.show()



class PrintMixin:
    def print_document(self, text):
        print(text)


class SaveMixin:
    def save_document(self, text):
        print(f"Сохранено: {text}")


class Document(PrintMixin, SaveMixin):
    def create(self, content):

        self.print_document(content)
        self.save_document(content)


if __name__ == "__main__":

    print("===== Задание 1 =====")
    ww = Werewolf()
    ww.howl()
    ww.bark()
    ww.transform()
    print(Werewolf.__mro__)


    print("\n===== Задание 2 =====")
    worker = Worker("Иван")
    worker.eat()
    worker.work()
    worker.sleep()


    print("\n===== Задание 3 =====")
    c1 = C1()
    c1.test()
    print(C1.__mro__)

    c2 = C2()
    c2.test()
    print(C2.__mro__)


    print("\n===== Задание 4 =====")
    doc = Document()
    doc.create("Важный документ")
