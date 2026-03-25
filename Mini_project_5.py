# Mini Project 5: Unique Visitor Counter
# Concepts: Set
# Track unique visitors.
# Requirements:
# Store visitor names in a set
# Avoid duplicates
# Print total unique visitors


# -- Stored visitors
visitors = set()

# -- Add visitor
def add_visitor(visitors, name):
    if name in visitors:
        print("="*40)
        print(f"  '{name}' already visited.")
        print("="*40)
    else:
        visitors.add(name)
        print("="*40)
        print(f"  '{name}' added successfully.")
        print("="*40)
    return visitors


# -- Remove visitor
def remove_visitor(visitors, name):
    if name not in visitors:
        print("="*40)
        print(f"  '{name}' not found.")
        print("="*40)
    else:
        visitors.remove(name)
        print("="*40)
        print(f"  '{name}' removed successfully.")
        print("="*40)
    return visitors


# -- Total unique visitors
def total_visitors(visitors):
    print("="*40)
    print(f"  Total Unique Visitors : {len(visitors)}")
    print("="*40)


# -- Display all visitors
def display_visitors(visitors):
    if not visitors:
        print("="*40)
        print("  No visitors found.")
        print("="*40)
    else:
        print("\n" + "="*40)
        print(f"  {'#':<5} {'Visitor Name':<20}")
        print("-"*40)
        for index, name in enumerate(sorted(visitors), start=1):
            print(f"  {index:<5} {name:<20}")
        print("-"*40)
        print(f"  Total : {len(visitors)}")
        print("="*40 + "\n")


# -- Search visitor
def search_visitor(visitors, name):
    print("="*40)
    if name in visitors:
        print(f"  '{name}' is in the visitor list.")
    else:
        print(f"  '{name}' is not in the visitor list.")
    print("="*40)



if __name__ == "__main__":
    running = True

    while running:
        print("\n" + "="*40)
        print("   1. Add Visitor")
        print("   2. Remove Visitor")
        print("   3. Search Visitor")
        print("   4. Display All Visitors")
        print("   5. Total Unique Visitors")
        print("   6. Exit")
        print("="*40)
        choice = input("   Select an option: ")

        if choice == "1":
            name = input("   Enter visitor name : ")
            add_visitor(visitors, name)

        elif choice == "2":
            name = input("   Enter visitor name : ")
            remove_visitor(visitors, name)

        elif choice == "3":
            name = input("   Enter visitor name : ")
            search_visitor(visitors, name)

        elif choice == "4":
            display_visitors(visitors)

        elif choice == "5":
            total_visitors(visitors)

        elif choice == "6":
            print("="*40)
            print("  Thank You!")
            print("="*40)
            running = False

        else:
            print("="*40)
            print("  Invalid option. Choose 1 to 6.")
            print("="*40)
