def calculate_discount(price, discount_percent):

    Calculates the final price after applying a discount.
    The discount is only applied if it is 20% or higher.

    Args:
        price (float or int): The original price of the item.
        discount_percent (float or int): The discount percentage.

    Returns:
        float: The final price after the discount, or the original price
               if the discount is less than 20%

    if not isinstance(price, (float, int)) or not isinstance(discount_percent, (float, int)):
        print("Error: Price and discount must be numeric values.")
        return price
    if discount_percent >= 20:
     discount_amount = price * (discount_percent / 100)
     final_price = price - discount_amount
      return final_price
    else:
    return price
def get_user_input():
    while True:
        try:
            original_price = float(input("Enter the original price of the item: $"))
            discount_percentage = float(input("Enter the discount percentage (%): "))

             final_price = calculate_discount(original_price, discount_percentage)
            if final_price == original_price:
                print(f"\nNo discount was applied since the discount was less than 20%.")
                print(f"The final price is: ${final_price:.2f}")
            else: 
                print(f"\nA {discount_percentage:.2f}% discount was applied.")
                print(f"The final price is: ${final_price:.2f}")
             break
        except ValueError: 
             print("Invalid input. Please enter valid numeric values for price and discount.")

get_user_input()               
     

    

