import os
import streamlit as st
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)

def main():
    st.title('Paraphraser')

    if not api_key:
        st.error('API key not found. Please set the GEMINI_API_KEY environment variable.')
        return
    
    user_input = st.text_area('Enter the text you want to paraphrase:')

    button = st.button('Paraphrase')

    if button:
        if not user_input:
            st.warning('Please enter some text to paraphrase.')
            return
        
        response = client.models.generate_content(
            model = 'gemini-3-flash-preview',
            contents = f'Improve this sentence professionally: {user_input}'
        )


        st.markdown(response.text)

if __name__ == '__main__':
    main()