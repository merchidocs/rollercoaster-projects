print("Welcome to the rollercoaster!")
height = int(input("What is your height cm? "))

if height == 120:
    print("You can the rollercoaster")

    age = int(input("what is your age? "))

    if age <= 12:
        print("Please pay $5")

    elif age <= 18:
        print("Please pay 47")

    else:
        print("Please pay $12")

else:
    print("You cannot the rollercoaster")