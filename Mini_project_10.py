# Mini Project 10: Number Utility Tool
# Concepts: Functions, Formatting
# 👉 Work with numbers.
# Requirements:
# Convert number to binary, octal, hex
# Format large numbers with commas
# Print scientific notation

# -- Convert number to binary, octal, hex
def convert_number(number):
    print("\n" + "="*55)
    print(f"{'NUMBER CONVERSION':^55}")
    print("="*55)
    print(f"  {'Decimal':<20} : {number}")
    print(f"  {'Binary':<20} : {bin(number)}")
    print(f"  {'Octal':<20} : {oct(number)}")
    print(f"  {'Hexadecimal':<20} : {hex(number)}")
    print(f"  {'Binary (clean)':<20} : {number:b}")
    print(f"  {'Octal  (clean)':<20} : {number:o}")
    print(f"  {'Hex    (clean)':<20} : {number:x}")
    print(f"  {'Hex    (upper)':<20} : {number:X}")
    print("="*55)


# -- Format large numbers with commas
def format_large_number(number):
    print("\n" + "="*55)
    print(f"{'NUMBER FORMATTING':^55}")
    print("="*55)
    print(f"  {'Raw Number':<25} : {number}")
    print(f"  {'Comma Formatted':<25} : {number:,}")
    print(f"  {'Comma + 2 Decimals':<25} : {number:,.2f}")
    print(f"  {'Zero Padded (15)':<25} : {number:015}")
    print(f"  {'Space Padded (15)':<25} : {number:15}")
    print(f"  {'Left Aligned (15)':<25} : {number:<15}")
    print(f"  {'Right Aligned (15)':<25} : {number:>15}")
    print(f"  {'Center Aligned (15)':<25} : {number:^15}")
    print("="*55)


# -- Scientific notation
def scientific_notation(number):
    print("\n" + "="*55)
    print(f"{'SCIENTIFIC NOTATION':^55}")
    print("="*55)
    print(f"  {'Number':<25} : {number}")
    print(f"  {'Scientific (e)':<25} : {number:e}")
    print(f"  {'Scientific (E)':<25} : {number:E}")
    print(f"  {'Scientific 2 dec':<25} : {number:.2e}")
    print(f"  {'Scientific 4 dec':<25} : {number:.4e}")
    print(f"  {'General Format':<25} : {number:g}")
    print("="*55)


# -- Number properties
def number_properties(number):
    import math
    print("\n" + "="*55)
    print(f"{'NUMBER PROPERTIES':^55}")
    print("="*55)
    print(f"  {'Number':<25} : {number}")
    print(f"  {'Square':<25} : {number ** 2:,}")
    print(f"  {'Cube':<25} : {number ** 3:,}")
    print(f"  {'Square Root':<25} : {math.sqrt(number):.4f}")
    print(f"  {'Cube Root':<25} : {number ** (1/3):.4f}")
    print(f"  {'Factorial':<25} : {math.factorial(int(number)):,}" if number <= 20
          else f"  {'Factorial':<25} : Too large to display")
    print(f"  {'Is Even':<25} : {'Yes' if number % 2 == 0 else 'No'}")
    print(f"  {'Is Odd':<25} : {'Yes' if number % 2 != 0 else 'No'}")
    print(f"  {'Is Prime':<25} : {'Yes' if all(number % i != 0 for i in range(2, int(math.sqrt(number)) + 1)) and number > 1 else 'No'}")
    print("="*55)


# -- Base converter (any base)
def base_converter(number, from_base, to_base):
    try:
        decimal     = int(str(number), from_base)  
        if to_base == 2:
            result  = bin(decimal)[2:]
        elif to_base == 8:
            result  = oct(decimal)[2:]
        elif to_base == 10:
            result  = str(decimal)
        elif to_base == 16:
            result  = hex(decimal)[2:].upper()
        else:
            digits  = []
            temp    = decimal
            while temp > 0:
                digits.append(str(temp % to_base))
                temp //= to_base
            result  = ''.join(reversed(digits))
        print("="*55)
        print(f"  {number} (Base {from_base}) = {result} (Base {to_base})")
        print("="*55)
    except ValueError:
        print("="*55)
        print("  Invalid number for the given base.")
        print("="*55)


# -- Number table
def number_table(number):
    print("\n" + "="*55)
    print(f"{'MULTIPLICATION TABLE — ' + str(number):^55}")
    print("="*55)
    for i in range(1, 11):
        print(f"  {number:>5} x {i:<5} = {number * i:>10,}")
    print("="*55)



if __name__ == "__main__":
    running = True

    while running:
        print("\n" + "="*55)
        print(f"{'NUMBER UTILITY TOOL':^55}")
        print("="*55)
        print("   1. Number Conversion  (Binary, Octal, Hex)")
        print("   2. Format Large Number (Commas, Padding)")
        print("   3. Scientific Notation")
        print("   4. Number Properties  (Square, Prime, etc)")
        print("   5. Base Converter     (Any Base)")
        print("   6. Multiplication Table")
        print("   7. Exit")
        print("="*55)
        choice = input("   Select an option: ")

        if choice == "1":
            number = int(input("   Enter a number : "))
            convert_number(number)

        elif choice == "2":
            number = float(input("   Enter a number : "))
            format_large_number(number)

        elif choice == "3":
            number = float(input("   Enter a number : "))
            scientific_notation(number)

        elif choice == "4":
            number = float(input("   Enter a number : "))
            number_properties(number)

        elif choice == "5":
            number     = input("   Enter number       : ")
            from_base  = int(input("   Enter current base : "))
            to_base    = int(input("   Enter target base  : "))
            base_converter(number, from_base, to_base)

        elif choice == "6":
            number = int(input("   Enter a number : "))
            number_table(number)

        elif choice == "7":
            print("="*55)
            print("  Thank you for using Number Utility Tool!")
            print("="*55)
            running = False

        else:
            print("="*55)
            print("  Invalid option. Choose 1 to 7.")
            print("="*55)