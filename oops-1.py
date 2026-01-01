#Object Oriented Programming - Python

#Example - 1 [ Basic Class | Basic Object ]
'''
class Product:
    name = "Laptop"
    price = 45000.00
    stock = 10
p = Product()
print(p.name) #Laptop
print(p.price) #45000.00
print(p.stock) #10
'''
#Example - 2 [ Basic Class | Basic Obejct ]
'''
class Product:
    def display_info(self):
        print("Laptop | 45000.0 | 10")
p = Product()
p.display_info()
#OP=> Laptop | 45000.0 | 10
'''
#Example - 3 [ Constructor - Parameterized Constructor ]
'''
class Product:
    def __init__(self,name,price,qty):
        self.name = name
        self.price = price
        self.qty= qty
P1 = Product("Laptop",45000.0,10)
P2 = Product("Mobile",35000.0,20)
print(P1.name) #Laptop
print(P2.name) #Mobile
print(P1.price) #45000.0
print(P2.price) #35000.0
'''
#Example - 4 [ Constructor - Non - Paramterized ]
'''
class Product:
    def __init__(self):
        print("I am From Product")
p = Product()
#OP=> I am From Product
'''

#Example - 5 [ Instance and Class Attributes ]
class Product:
    Company = "Amazon" #Class Attribute
    def __init__(self,name,price,qty):
        self.name = name #Instance Attribute
        self.price = price #Instance Attribute
        self.qty = qty #Instance Attribute
P1 = Product("Laptop",45000.0,10)
P2 = Product("Maobile",35000.0,20)

print(P1.name) #Laptop
print(P2.name) #Mobile

print(P1.Company) #Amazon
print(P2.Company) #Amazon
