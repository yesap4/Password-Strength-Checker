# Modules
import streamlit as st 
import re
# Page Config
st.set_page_config(page_title="Password Strength Checker", page_icon='🔒')
#Page Title
st.title('🔒Password Strength Checker')

#Description

st.markdown('''
## Welcome To The Ultimate Password Strength Checker 👋
Use This Tool To Check The Strength Of Your Password And Get Suggestions On How to Make It Stronger 🔒 \n
We will Give You Helpful Tips To Create A Strong Password     
            ''')

# Input Password

password = st.text_input('## Enter Your Password: ',type = 'password')

# Password Strength Check

feedback =  [] # To Store Feedback Messages

score = 0 #To Store Password Strength Score


if password:  # If password is entered
    if len(password) >= 8: # Check If length of the password is at least 8 characters
        score+=1

    else: # Length Check Failed
        feedback.append('❌ Password Should Be At Least 8 Characters Long.')
    
    if re.search(r'[A-Z]', password) and re.search(r'[a-z]',password): # Check for Upper and Lower Case
        score+=1 
    else: # Case Check Failed
        feedback.append('❌ Password Should Contain Both Upper and Lower Case Characters.')
    if re.search(r'\d',password): # Check for Digits
        score+=1
    else: # Digit Check Failed
        feedback.append('❌ Password Should Contain At Least One Digit.') 
    if re.search(r'[!@#$%&*]',password): # Check for Special Characters
        score+=1
    else: # Special Character Check Failed
        feedback.append('❌ Password Should Contain At Least One Special Character(!@#$%&*).')
    if score == 4: # Strong Password
        feedback.append('### ✔️ Your Password is Strong.🎉')

    elif score == 3: # Medium Strength Password
        feedback.append('### 🟡 Your Password Has Medium Strength. It Could Be Stronger.')
    else: # Weak Password
        feedback.append('### 🔴 Your Password is Weak. Please Make It Stronger.')

    if feedback: # If There is any feedback to show
        st.markdown('## Improvement Suggestion') # Show Improvement Suggestions
        for tip in feedback: # Iterate Through Feedback List
            st.write(tip) # Display Each Feedback Message


else: # If No Password is Entered
    st.info('### Please Enter Your Password To Get Started.')   
    
# Program Ends Here!
