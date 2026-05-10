from helper import *
import streamlit as st


st.title("Calculator")


n1=st.number_input("Enter the first Number : ")
n2=st.number_input("Enter the second Number : ") 

operator = st.selectbox('operation',['Addition','Subtraction','Multiplication','Division','Power','Floor'])

if st.button('show result'):
    if operator == 'Addition':
        st.write(add(n1,n2))
    elif operator == 'Subtraction':
        st.write(sub(n1,n2))
    elif operator == 'Multiplication':
        st.write(mul(n1,n2))
    elif operator == 'Division':
        st.write(divide(n1,n2))
    elif operator == 'Power':
        st.write(power(n1,n2))
    elif operator == 'Floor':        
        st.write(floor(n1,n2)) 
    else:
        st.write('Please select valid option from above')
            

    


