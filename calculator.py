x=float(input("What is x: "))
y=float(input("What is y: "))
z=input("What operation do you want to perform? A for addition, S for subtraction, M for multiplication, D for division :  ").strip()
if z == "A".lower():
    print("your answer is: ", round(x + y, 2))
elif z == "s".lower():
    print("your answer is: ", round(x - y, 2))
elif z == "m".lower():
    print("your answer is: ", round(x * y, 2))
elif z == "d".lower():
    print("your answer is: ", round(x / y, 2))