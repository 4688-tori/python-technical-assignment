print("Welcome to Mama Njeri's Vegetable Shop!")

# Store vegetable names and prices
sukuma = 20
tomatoes = 10
onions = 15
potatoes = 30
cabbage = 50

# Display vegetable prices
print("Sukuma: KES", sukuma)
print("Tomatoes: KES", tomatoes)
print("Onions: KES", onions)
print("Potatoes: KES", potatoes)
print("Cabbage: KES", cabbage)


# Ask for customer's name
customer_name = input("What is your name? ")

# Greet the customer
print(f"Karibu, {customer_name}!")

item = input("Which vegetable would you like? ").lower()

# Ask for quantity
quantity = int(input("How many do you want? "))

# Calculate total price
if item == "sukuma":
    total = sukuma * quantity
elif item == "tomatoes":
    total = tomatoes * quantity
elif item == "onions":
    total = onions * quantity
elif item == "potatoes":
    total = potatoes * quantity
elif item == "cabbage":
    total = cabbage * quantity
else:
    total = 0
    print("Sorry, that vegetable is unavailable.")

# Display the bill
if total > 0:
    print(f"Your total bill is KES {total}")
