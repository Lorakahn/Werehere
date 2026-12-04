products = {
    "apple": 0.5,
    "banana": 0.3,
    "orange": 0.4
}
user_input = input("Enter the products you want to buy (comma-separated): ").split(",")
basket = []
total_cost = 0
for item in user_input:
    item = item.strip().lower()
    if item in products:
        total_cost += products[item]
        basket.append(item)
    else:
        print(f"{item} is not available.")
print ("Your basket contains:", ", ".join(basket))        
print(f"Total cost: ${total_cost:.2f}")
