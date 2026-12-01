class calculator:
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def sub(self):
        return self.a - self.b

    def mul(self):
        return self.a * self.b

    def div(self):
        if self.b != 0:
         return self.a / self.b
        else:
            return "cannot be divide by zero"

        
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))  

c1 = calculator (num1,num2)

print("addition:",c1.add())
