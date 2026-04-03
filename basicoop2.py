class calculator:
    def add(self,a,b):
        return a+b

    def substract(self,a,b):
        if(a>b): return a-b
        elif(b>a): return b-a
        else: return "0"

    def multiplication(self,a,b):
        return a*b
    def division(self,a,b):
        return a/b
    def modulus(self,a,b):
        return a%b


c = calculator()
print(f"Add : ${c.add(34,11)}")
print(f"Substract : ${c.substract(34,11)}")
print(f"Multiplication : ${c.multiplication(34,11)}")
print(f"Division : ${c.division(34,11)}")
print(f"Modulus : ${c.modulus(34,11)}")