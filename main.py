#Tip calculator v1.0
print("Welcome to the Tip Calculator!")
total = float(input("What was the total bill?\n$"))
tip = int(input("How much would you like to give? 10, 12 or 15?\n"))

if tip == 10:
    tip = (total * 0.1)
elif tip == 12:
    tip = (total * 0.12)
elif tip == 15:
    tip = (total * 0.15)
else:
    input("Choose a valid number (10, 12 or 15):")

split = int(input("How many people to split the bill?\n"))

result = round((total + tip) / split, 2)

print(f"Each person should pay: ${result}")