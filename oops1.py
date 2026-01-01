#OOP's
#Example 1
'''
class product:
    name="laptop"
    price=95000.00
    stock=20
p=product()  # <__main__.product object at 0x100891a90>
print(p.name) #laptop
print(p.price) # 95000.0
print(p.stock)#20
'''



#Example -2









#Example -3  [Constructor - parameterized Constructor ]
'''
class product:
    def __init__(self,name,price,qty):
        self.name=name
        self.price=price
        self.qty=qty
p1=product("laptop",45000.00,10)
p2=product("Mobile",35000.00,20)

print(p1.name)
'''

#
'''

class product:
    company="Amazon"
    def __init__(self,name,price,qty):
        self.name=name
        self.price=price
        self.qty=qty
p1=product("laptop", 45000.0, 10)

print(p1.name)
print(p1.company)
'''
