class hello:
    a = 10
    @classmethod
    def show(cls):
        print(f"The class attribute is {cls.a}")

    @property
    def show_property(self):
        self.name = "Aryan"
        print(f"This is a property that is set {self.name}")

o = hello()
a = 11
o.show()
# o.show_property
print(o.show_property)
print(o.name)



