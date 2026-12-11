#QUESTION
#Build a weight converter that converts the weight entered in pounds convert and the weight into kilos and vice versa.
#NOTE: Anything apart from unit required should display an error message

weight = float(input("Weight: "))
unit = input("(L)bs or (K)g: ").lower()
if unit == 'l':
    print(f"You are {weight * 0.45} kilos")
elif unit == 'k':
    print(f"You are {weight / 0.45} pounds")
else:
    print("Inavlid Unit")
