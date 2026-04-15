import streamlit as st

def main():
    st.title('Calculator')

    inputOne = st.number_input('Enter the first number:', value=None, placeholder='Enter a number')
    inputTwo = st.number_input('Enter the second number:', value=None, placeholder='Enter a number')

    operation = st.selectbox('Select an operation:', ['+', '-', '*', '/'])

    button = st.button('Calculate')

    if button:
        if inputOne is None or inputTwo is None:
            st.warning('Please enter both numbers.')
            return
        
        if operation == '+':
            st.success(f'Result: {inputOne} + {inputTwo} = {inputOne + inputTwo}')
        elif operation == '-':
            st.success(f'Result: {inputOne} - {inputTwo} = {inputOne - inputTwo}')
        elif operation == '*':
            st.success(f'Result: {inputOne} * {inputTwo} = {inputOne * inputTwo}')
        elif operation == '/':
            if inputTwo == 0:
                st.error('Cannot divide by zero.')
                return
            st.success(f'Result: {inputOne} / {inputTwo} = {inputOne / inputTwo}')
        

if __name__ == '__main__':
    main()