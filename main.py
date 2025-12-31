import streamlit as st 
import re

st.set_page_config(page_title="Password Strength Checker", page_icon='🔒')

st.title('🔒Password Strength Checker')

st.markdown('''
## Welcome To The Ultimate Password Strength Checker 👋
Use This Tool To Check The Strength Of Your Password And Get Suggestions On How to Make It Stronger 🔒 \n
We will Give You Helpful Tips To Create A Strong Password     
            ''')

password = st.text_input('## Enter Your Password: ',type = 'password')

feedback =  []

score = 0


if password:
    if len(password) >= 8:
        score+=1

    else:
        feedback.append('❌ Password Should Be At Least 8 Characters Long.')

    if re.search(r'[A-Z]', password) and re.search(r'[a-z]',password):
        score+=1
    else:
        feedback.append('❌ Password Should Contain Both Upper and Lower Case Characters.')
    if re.search(r'\d',password):
        score+=1
    else:
        feedback.append('❌ Password Should Contain At Least One Digit.') 
    if re.search(r'[!@#$%&*]',password):
        score+=1
    else:
        feedback.append('❌ Password Should Contain At Least One Special Character(!@#$%&*).')
    if score == 4:
        feedback.append('### ✔️ Your Password is Strong.🎉')

    elif score == 3:
        feedback.append('### 🟡 Your Password Has Medium Strength. It Could Be Stronger.')
    else:
        feedback.append('### 🔴 Your Password is Weak. Please Make It Stronger.')

    if feedback:
        st.markdown('## Improvement Suggestion')
        for tip in feedback:
            st.write(tip)


else:
    st.info('### Please Enter Your Password To Get Started.')   
    