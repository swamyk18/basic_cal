from helper import *

Flag=True
while(Flag):
    print("""
    select the operation to do on two numbers  
    1.Addition 
    2.Subtraction 
    3.Multiplication 
    4.Divisiojn
    5.Power
    6.floor
    6.Exit
    """)
    operator =int(input('Enter the option From above : '))

    if operator==1:
        print(add(n1,n2))
    elif operator ==2:
        print(sub(n1,n2))
    elif operator==3:
        print(mul(n1,n2))
    elif operator==4:
        print(divide(n1,n2))
    elif operator==5:
        print(power(n1,n2))
    elif operator==6:
        Flag=False
        break

    else:
        print('Please select valid option from above')

    n1=int(input("Enter the first Number : "))
    n2=int(input('Enter the second Number : '))


