# Find the area or length or perimeter

def find_area():
    height = int(input("Enter the height: "))
    base = int(input("Enter the base: "))

    area = (base*height) * 0.5
    print(f'area is {area}')

def perimeter():
    height = int(input("Enter the height: "))
    base = int(input("Enter the base: "))
    hyp = int(input("Enter the hypotenuse: "))

    peri = height + base + hyp

    print(f'perimeter is {peri}')

def length():
    uheight = int(input("Enter the height: "))
    ubase = int(input("Enter the base: "))
    uhyp = int(input("Enter the hypotenuse: "))

    if uheight == 0:
        ans = ((uhyp**2) - (ubase**2)) ** 0.5
        missing = "height"
    elif ubase == 0:
        ans = ((uhyp**2) - (uheight**2)) ** 0.5
        missing = "base"
    elif uhyp == 0:
        ans = ((uheight**2) + (ubase**2)) ** 0.5
        missing = "hypotenuse"
    
    print(f'the missing {missing} is {ans}')



#********MAIN MODULE********

user_demand = input("What would you like to find?\nThe area, length or perimeter\n(A,L,P)")
if user_demand == "A":
    find_area()
elif user_demand == "L":
    length()
elif user_demand == "P":
    perimeter()
else:
    print("False input.")

