import streamlit as st
import random

st.title("GUESS NUMBER GAME")
secret_number = random.randint(1,10)
guess = st.number_input("Guess a number from (1-10)",(1-10))
if st.button("Submit"):
    if guess < secret_number:
        st.write("Too low!")
    elif guess > secret_number:
        st.write("Too high!")
    else:
        st.write("Correct")
