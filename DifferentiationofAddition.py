from decimal import Decimal

class DifferentiationOfAddition:
    def Diff(self,choice):
        match choice:
            case 1:
             power=int(input("Enter your First Power:"))
             power2=int(input("Enter your Second Power:"))
             if power and power2 !=0:
              print(f"dy/dx= {power}x^{power-1}+{power2}x^{power2-1}")

             else:
                print("Power Can Not Be Zero")

            case 2:
                powerdecimal=Decimal(input("Enter your First Power:"))
                powerdecimal2=Decimal(input("Enter your Second Power:"))
                if powerdecimal and powerdecimal2 !=0:
                    print(f"dy/dx= {powerdecimal}x^{powerdecimal-1}+{powerdecimal2}x^{powerdecimal2-1}")

                else:
                    print("Power Can Not Be Zero")

            case _:
                print("Enter Valid Input")


print("Continuing Improving.......")
print("1. Power is whole (x^n)")
print("2. Power is fractional (x^a)")
obj=DifferentiationOfAddition()
choice=int(input("Enter your choice:"))
obj.Diff(choice)
          

              
