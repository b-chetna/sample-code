try:
    a = input("Enter the side 1 of the triangle : ")
    while "." in a or int(a)<1 or int(a)>99:
        if "." in a :
            print("Invalid input(decimal value)")
        elif int(a)<1:
            print("Invalid input")
        elif int(a)<1 or int(a)>99:
            print("Invalid input")
        a = input("Re-Enter the side 1 of the triangle : ")
    b = input("Enter the side 2 of the triangle : ")
    while "." in b or int(b)<1 or int(b)>99:
        if "." in b :
            print("Invalid input(decimal value)")
        elif int(b)<1:
            print("Invalid input")
        elif int(b)<1 or int(b)>99:
            print("Invalid input")
        b = input("Re-Enter the side 2 of the triangle : ")
    c = input("Enter the side 3 of the triangle : ")
    while "." in c or int(c)<1 or int(c)>99:
        if "." in c :
            print("Invalid input(decimal value)")
        elif int(c)<1:
            print("Invalid input")
        elif int(c)<1 or int(c)>99:
            print("Invalid input")
        c = input("Re-Enter the side 3 of the triangle : ")
    a=int(a)
    b=int(b)
    c=int(c)
    if a<b+c and b<a+c and c<a+b : 
        if a==b==c :
            print("\nEquilateral Triangle.\n")
        elif a==b or b==c or c==a :
            print("\nIsosceles Triangle.\n")
        else:
            print("\nScalene Triangle.\n")
    else:
        print("\nNot a triangle.\n")
except:
    print("Invalid Input characters not allowed")
