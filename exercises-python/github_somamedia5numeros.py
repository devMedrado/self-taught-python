number1 = int(input("Type the first number: "))
number2 = int(input("Type the second number: "))
number3 = int(input("Type the third number: "))
number4 = int(input("Type the fourth number: "))
number5 = int(input("Type the fifth number: "))
if number1 > number2 and number1 > number3 and number1 > number4 and number1 > number5:
    biggest = number1
elif number2 > number1 and number2 > number3 and number2 > number4 and number2 > number5:
    biggest = number2
elif number3 > number2 and number3 > number1 and number3 > number4 and number3 > number5:
    biggest = number3
elif number4 > number3 and number4 > number2 and number4 > number1 and number4 > number5:
    biggest = number4
else:
    biggest = number5
print(f"The biggest number is: {biggest}")