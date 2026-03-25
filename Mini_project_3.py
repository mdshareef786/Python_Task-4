#  Mini Project 3: Shopping Cart System
# Concepts: List, Dictionary, Loop
# Simulate an online cart.
# Requirements:
# Add products (name, price, quantity)
# Calculate total bill
# Remove item from cart
# Display all items in formatted way

cart = []

# -- Add product
def add_product(cart, name, price, quantity):
    for item in cart:
        if item["name"].lower() == name.lower():
            item["quantity"] += quantity
            print(f"'{name}' quantity updated to {item['quantity']}.")
            return cart
    cart.append({"name": name, "price": price, "quantity": quantity})
    print(f"'{name}' added to cart.")
    return cart


# -- Remove product
def remove_product(cart, name):
    for item in cart:
        if item["name"].lower() == name.lower():
            cart.remove(item)
            print(f"'{name}' removed from cart.")
            return cart
    print(f"'{name}' not found in cart.")
    return cart


# -- Calculate total bill
def calculate_total(cart):
    return sum(item["price"] * item["quantity"] for item in cart)


# -- Display cart
def display_cart(cart):
    if not cart:
        print("Your cart is empty.")
        return

    print("\n" + "=" * 60)
    print(f"             YOUR SHOPPING CART")
    print("=" * 60)
    print(f"  {'#':<5} {'Product':<20} {'Price':>8} {'Qty':>6} {'Subtotal':>10}")
    print("-" * 60)

    for index, item in enumerate(cart, start=1):
        subtotal = item["price"] * item["quantity"]
        print(f"  {index:<5} {item['name']:<20} {item['price']:>8.2f} {item['quantity']:>6} {subtotal:>10.2f}")

    print("-" * 60)
    print(f"  {'Total Bill':>40}  ₹{calculate_total(cart):>8.2f}")
    print("=" * 60 + "\n")


# -- Apply discount
def apply_discount(cart, discount_percent):
    total    = calculate_total(cart)
    discount = (discount_percent / 100) * total
    final    = total - discount

    print("=" * 60)
    print(f"  {'Original Cost':<30}  ₹{total:>8.2f}")
    print(f"  {'Discount ({:.0f}%)'.format(discount_percent):<30}  ₹{discount:>8.2f}")
    print(f"  {'Final Cost':<30}  ₹{final:>8.2f}")
    print("=" * 60 + "\n")
    return final



# -- Adding products
add_product(cart, "I phone",        68000,  1)
add_product(cart, "Hp Laptop",    80000,  1)
add_product(cart, "Boat Headphones",  850,  2)
add_product(cart, "Asus Notebook",     50000,  4)
add_product(cart, "Samsung S24",        100000,  2)  


display_cart(cart)

# -- Remove a product
remove_product(cart, "Asus Notebook")

# Non-existent item test
remove_product(cart, "Mouse")       

display_cart(cart)

# -- Apply discount
apply_discount(cart, 10)