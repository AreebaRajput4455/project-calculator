def add(a,b):
    return a + b

def sub(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    return a / b

def avg(a,b):
    return (a + b)/2

print("please select a operation :\n" \
      "1.Addition\n" \
      "2.Subtraction\n" \
      "3.Multiplication\n" \
      "4.Division\n "\
      "5.Average\n")

select = int(input("select a operation from 1,2,3,4,5: "))
a = int(input("enter 1st number: "))
b = int(input("enter 2st number: "))

if select == 1:
    print(a, "+", b, "=", \
         add(a,b))
elif select == 2:
    print(a, "-" , b, "=", \
         sub(a,b))
elif select == 3:
    print(a, "*" ,b, "=", \
         multiply(a,b))
elif select == 4:
    print(a, "/" ,b, "=", \
         divide(a,b))
elif select == 5:
    print("(",a, "+" ,b,")","/","2", "=", \
         avg(a,b))
else:
    print("Invalid operation! pls select again!")