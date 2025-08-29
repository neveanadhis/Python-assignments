price = int(input("Enter the original price: "))
discount_percent = int(input("Enter the discount percentage: "))

def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = (price * discount_percent) / 100
        discounted_price = price - discount_amount
        return discounted_price
        
    else:
        return price
    
final_price = calculate_discount(price, discount_percent)
print(f"The final price after discount is: {final_price}")
    

    
