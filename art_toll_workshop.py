def greet_customer():
    print("Welcome to the Art Supplies Workshop")
    print("Tools all ready for you!")

greet_customer()

price_per_item = float(input("Enter the price per item in dollars: "))
items_sold = int(input("Enter the number of items sold: "))

def calculate_total(price, items):
    total = price * items
    return total

total_cost = calculate_total(price_per_item, items_sold)
rounded_total = round(total_cost, 2)
print("Total Cost:", rounded_total)

amount_paid = float(input("Enter the amount paid by the customer: "))

def calculate_change(paid, total):
    change = paid - total
    return change

change_due = calculate_change(amount_paid, rounded_total)
rounded_change = round(change_due, 2)

def thank_you_message(items):
    if items >= 5:
     return "Wow, big order! Thanks for your support."
    else:
     return "Thanks for stopping by the center!"

closing_message = thank_you_message(items_sold)

print("")
print("=======================")
print("======Art Tools Workshop===========")
print("Price Per Tool: ", price_per_item)
print("Cups sold:", items_sold)
print("total cost:", rounded_total)
print("amount paid:", amount_paid)
print("change due:", rounded_change)
print(closing_message)
print("====================================")


