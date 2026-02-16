class Product:
    def __init__(self,product_name,price,stock):
        self.product_name=product_name
        self.price=price
        self.stock=stock

    def product_info(self):
        return f"The name of the product is {self.product_name} , its Price is {self.price} and the remaining stock is {self.stock} "

class Customer:
    def __init__(self,customer_name,customer_email):
        self.customer_name=customer_name
        self.customer_email=customer_email

    def customer_info(self):
        return f"The name of the customer is {self.customer_name} and the customers email address is {self.customer_email} "


class Cart:
    def __init__(self,add_product,remove_product,view_cart):
        self.add_product=add_product
        self.remove_product=remove_product
        self.view_cart=view_cart

    def cart_info(self):
        return f"The number of products added are {self.add_product},the number of products removed are {self.remove_product} and the total number of products purchased are {self.view_cart}"

class Order:
    def __init__(self,calculate_total,checkout):
        self.calculate_total=calculate_total
        self.checkout=checkout

    def order_info(self):
        return f"The total order is {self.calculate_total} , The total amount to pay is {self.checkout}"

#object
product1=Product("a box of biscuit",320,15)
print(product1.product_info())
product2=Product("one 1500grams bread",500,12)
print(product2.product_info())
customer1=Customer("Alex ","Alexoti@gmail.com")
print(customer1.customer_info)
customer2=Customer("Felix Ali","Alifex@gmail.com")
print(customer2.customer_info)
cart1=Cart(6,2,4)
print(cart1.cart_info)
cart2=Cart(8,3,5)
print(cart2.cart_info)
order1=Order(8,38000)
print(order1.order_info)
Order2=Order(10,100000)
print(Order2.order_info)