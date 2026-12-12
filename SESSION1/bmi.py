import streamlit as st

st.title("BMI Calculator")

st.write("Find out your Body Mass Index")

name = st.text_input("Enter your name")

weight = st.number_input("Enter your weight (kg)", min_value=1.0)

height = st.number_input("Enter your height (cm)", min_value=1.0)

if st.button("Calculate BMI"):

    height_m = height / 100
    bmi = weight / (height_m ** 2)

    if bmi < 18.5:
        category, tip = "Underweight", "Maintain a balanced diet."

    elif bmi < 25:
        category, tip = "Normal", "Keep maintaining healthy habits."

    elif bmi < 30:
        category, tip = "Overweight", "BMI is only a general screening measure."

    else:
        category, tip = "Obese", "Consult a healthcare professional."

    st.success(f"{name}, your BMI is {bmi:.1f}")

    st.write("Category:", category)
    st.info(tip)