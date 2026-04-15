import streamlit as st
import os
from google import genai
from dotenv import load_dotenv


load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)

def main():
    st.title('Simple Gemini App')

    
    if not api_key:
        st.error('API key not found. Please set the GEMINI_API_KEY environment variable.')
        return

    user_input = st.text_input('Enter your message:')

    button = st.button('Send')

    if button:
        if not user_input:
            st.warning('Please enter a message.')
            return
        
        response = client.models.generate_content(
            model='gemini-3-flash-preview',
            contents=user_input
        )

        st.markdown(response.text)

if __name__ == '__main__':
    main()