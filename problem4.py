class OrderItem:
    def __init__(self, dish_name, unit_price, portions):
        self.dish_name = dish_name
        self.unit_price = unit_price
        self.portions = portions
    def __str__(self):
        return f"{self.dish_name}: {self.portions} portion(s) at ${self.unit_price}"
    def __repr__(self):
        return f"OrderItem('{self.dish_name}', {self.unit_price}, {self.portions})"
    def __add__(self, meal):
        if isinstance(meal, OrderItem):
            if self.dish_name == meal.dish_name:
                return f"{self.dish_name}: {self.portions + meal.portions} portion(s) at ${self.unit_price}"
            else:
                return NotImplemented
        if isinstance(meal, int):
            return f"{self.dish_name}: {self.portions + meal} portion(s) at ${self.unit_price}"
        else:
            return NotImplemented
    def __eq__(self, meal):
        if (meal, OrderItem):
            if self.dish_name == meal.dish_name and self.unit_price == meal.unit_price:
                return True
            else:
                return NotImplemented
    def __bool__(self):
        return self.portions > 0
    
item1 = OrderItem("Burger", 8.5, 2)
item2 = OrderItem("Burger", 8.5, 3)
item3 = OrderItem("Salad", 5.0, 0)

print(str(item1))
print(repr(item1))
print(item1 + item2)
print(item1 + 2)
print(item1 == item2)
print(bool(item1))
print(bool(item3))
