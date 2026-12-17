class hello:
    a = 10
    @classmethod
    def show(cls):
        print(f"The class attribute is {cls.a}")

o = hello()
a = 11
o.show()