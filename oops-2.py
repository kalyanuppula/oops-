
    def update_discount(cls,new_discount):
        cls.discount = new_discount

    #Static Method
    @staticmethod
    def is_available(qty):
        if qty > 0:
            print("Available")
        else:
            print("Out of Stock")

#Creating a Product
P1 = Product("Laptop",50000,30)

#Display the Product Details
print(P1.name) #Laptop
print(P1.price) #50000
print(P1.qty) #30

#Apply Discount
P1.apply_discount()

#Display the Product Details
print(P1.name) #Laptop
print(P1.price) #45000.0
print(P1.qty) #30


#Update Discount [ 20% ]
Product.update_discount(20)

#Apply Discount
P1.apply_discount()


#Display the Product Details
print(P1.name) #Laptop
print(P1.price) #36000.0
print(P1.qty) #30
