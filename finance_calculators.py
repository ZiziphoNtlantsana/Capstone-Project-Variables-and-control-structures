import math

print("="* 100)
# Display Options to the User
print("Investment - To calculate the amount of interest you will earn on your investment")
print("Bond -  To calculate the amount you will have to pay on your home loan")
print("="* 100)
print()

# Request the User to pick a calculator
# Use .lower() to convert user input to lower case
user_choice = input("Pick between Investment and Bond from the options to proceed: ").lower()


# Investment Calculator 
if user_choice == "investment":

    # Request input from the user
    P = round(float(input("Enter the amount you are depositing: ")), 2)
    r = float(input("Enter the interest rate: "))
    t = int(input("Enter the number of years you plan on investing: "))

# Convert interest rate from percentage to decimal
    r = r / 100

    # Request user to confirm the type of interest they would like
    interest = input("Do you want simple or compound interest? ").lower()  

    # Calculate simple interest based on user's choice
    if interest == "simple":
        A = round(P * (1 + r * t), 2)
        print(f"The total amount after {t} years with simple interest is: R{A:.2f}")
    # Calculate compound interest based on user's choice
    elif interest == "compound":
        A = round(P * math.pow((1 + r), t), 2)
        print(f"The total amount after {t} years with compound interest is: R{A:.2f}")
    else:
        print("Invalid input. Please enter either simple or compound")

 
# Bond Calculator
elif user_choice == "bond":
    P = float(input("Please enter the present value of the house: "))
    annual_rate = float(input("Please enter the annual interest rate: "))
    n = float(input("Please enter the number of months to repay the bond: "))
    
    # Convert annual interest rate  to a monthly decimal
    i = (annual_rate / 100) / 12
    total_repayment = (i * P) / (1-(1+i) **(-n))
    print(f"Your monthly bond repayment is: R{round(total_repayment,2)}")

else:
    print("Invalid input. Please enter either investment or bond")

