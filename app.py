from helper import *
import streamlit as st


st.title("Calculator")


n1=st.number_input("Enter the first Number : ")
n2=st.number_input("Enter the second Number : ") 
st.write("""
        select the operation to do on two numbers  
        1.Addition 
        2.Subtraction 
        3.Multiplication 
        4.Divisiojn
        5.Power
        6.floor
""")
operator =int(st.number_input('Enter the option From above : '))
    # n1=int(input("Enter the first Number : "))
    # n1=st.number_input("Enter the first Number : ")
    # n2=int(input('Enter the second Number : '))
       



if operator==1:
    st.write(add(n1,n2))
elif operator ==2:
    st.write(sub(n1,n2))
elif operator==3:
    st.write(mul(n1,n2))
elif operator==4:
    st.write(divide(n1,n2))
elif operator==5:
    st.write(power(n1,n2))
elif operator==6:        
    st.write(floor(n1,n2)) 
else:
    st.write('Please select valid option from above')
        

    


