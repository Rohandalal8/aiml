class Product:
    count = 0

    def __init__(self, name, price):
        self.name = name
        self.price = price
        Product.count += 1

    # instance method
    def display(self):
        print(f"Price of {self.name} is Rs.{self.price}") 

    @classmethod
    def get_count(cls):
        print(f"Total products created: {cls.count}")

    @staticmethod
    def cal_discount(price, discount):
        print(f"Discounted price is Rs.{price - (price * discount / 100)}")

product1 = Product("Laptop", 50_000)
product2 = Product("Mobile", 20_000)
product3 = Product("Tablet", 15_000)

product1.display()
product2.display()
product3.display()

Product.get_count()
Product.cal_discount(product1.price, 10)