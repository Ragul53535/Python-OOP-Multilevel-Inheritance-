#MULTILEVEL INHERITANCE

class a:
    def initialize(self):
        self.a = 10
        self.b = 20

    def addition(self):
        self.c = self.a + self.b
        print("addition:",self.c)

class b(a):
    def subtraction(self):
        self.c = self.a - self.b
        print("subtraction:",self.c)

class c(b):
    def multiplication(self):
        self.c = self.a * self.b
        print("multiplication:",self.c)


result = c()

result.initialize()

result.addition()

result.subtraction()

result.multiplication()