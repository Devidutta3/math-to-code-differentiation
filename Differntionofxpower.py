from decimal import Decimal

class SimpleDifferentiationOneVariable:

    def calculate(self, choice):
        match choice:

            case 1:
                power = int(input("Enter your power: "))

                if power != 0:
                    print(f"dy/dx = {power}x^{power - 1}")
                else:
                    print("Power cannot be zero")

            case 2:
                power = Decimal(input("Enter fractional power: "))

                if power != 0:
                    print(f"dy/dx = {power}x^{power - 1}")
                else:
                    print("Power cannot be zero")

            case _:
                print("Enter Valid Input")


print("Continuing Improving.......")
print("1. Power is whole (x^n)")
print("2. Power is fractional (x^a)")

choice = int(input("Enter your choice: "))

obj = SimpleDifferentiationOneVariable()
obj.calculate(choice)
