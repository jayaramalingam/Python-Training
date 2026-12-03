op=int(input("1 area of square , 2 area of circle , 3 area of retangle"))
match op:
    case 1:
        a=int(input("enter the area"))
        area_of_sqrt=a*a
        print(area_of_sqrt)
    case 2:
        r=int(input("enter r value"))
        area_of_circle=3.14*(r*r)
        print(area_of_circle)
    case 3:
        l=float(input("enter l value"))
        b=float(input("enter b value"))
        area_of_retangle=l*b
        print(area_of_retangle)

    