# Mini Project 6: String Formatter Tool
# Concepts: String Formatting
# Build a formatting utility.
# Requirements:
# Input name and product
# Display formatted sentence
# Show padded output (left, right, center)


# -- Formatted sentence
def formatted_sentence(name, product):
    print("="*50)
    print(f"  Hello, {name}! You have ordered '{product}'.")
    print(f"  Thank you for choosing us, {name}!")
    print("="*50)


# -- Padded output
def padded_output(name, product):
    width = 40
    print("\n" + "="*50)
    print("   PADDED OUTPUT")
    print("="*50)

    # -- Left aligned
    print(f"  {'Left Aligned':<15} : |{name:<{width}}|")
    print(f"  {'Left Aligned':<15} : |{product:<{width}}|")
    print("-"*50)

    # -- Right aligned
    print(f"  {'Right Aligned':<15} : |{name:>{width}}|")
    print(f"  {'Right Aligned':<15} : |{product:>{width}}|")
    print("-"*50)

    # -- Center aligned
    print(f"  {'Center Aligned':<15} : |{name:^{width}}|")
    print(f"  {'Center Aligned':<15} : |{product:^{width}}|")
    print("="*50)




if __name__ == "__main__":
    running = True

    while running:
        print("\n" + "="*50)
        print("   STRING FORMATTER TOOL")
        print("="*50)
        print("   1. Formatted Sentence")
        print("   2. Padded Output")
        print("   3. Exit")
        print("="*50)
        choice = input("   Select an option: ")

        if choice == "1":
            name    = input("   Enter your name    : ")
            product = input("   Enter product name : ")
            formatted_sentence(name, product)

        elif choice == "2":
            name    = input("   Enter your name    : ")
            product = input("   Enter product name : ")
            padded_output(name, product)

        elif choice == "3":
            print("="*50)
            print("  Thank You!")
            print("="*50)
            running = False

        else:
            print("="*50)
            print("  Invalid option. Choose 1 to 6.")
            print("="*50)
