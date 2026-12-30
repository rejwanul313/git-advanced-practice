def calculator_total(price, quantity):
    return price*quantity


# def calculate_discount(price, discount_percent):
#     return price * (1 - discount_percent / 100)

def calculate_discount(price, discount_percent):
    return price + (price * discount_percent / 100)
