class Item:
    def __init__(self, upc=None, category=None, name=None, price=None):
        self.upc = upc 
        self.category = category 
        self.name = name 
        self.price = price 

    # Setters
    def setUpc(self, upc):
        self.upc = upc

    def setCategory(self, category):
        self.category = category

    def setName(self, name):
        self.name = name

    def setPrice(self, price):
        self.price = price
    
    def __str__(self):
        return f"UPC: {self.upc}, Category: {self.category.upper()}, Name: {self.name.upper()}, Price: ${self.price:.2f}"

    def toString(self):
        return str(self)

# Example
i = Item(420012347654, "produce", "avocado", 2.0)    
print(i.toString())  
