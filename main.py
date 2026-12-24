import streamlit as st

st.title("Advanced BMI Calculator")

with st.sidebar:

    st.header("Your Data")
    name = st.text_input(label="Name:")
    weight = st.number_input(label="Weight (kg):", min_value=1.0, max_value=300.0, value=70.0)
    height = st.slider(label="Height (cm):", min_value=100, max_value=220, value=170)

if st.button("Calculate BMI"):

    height_m = height / 100
    bmi = weight / (height_m ** 2)

    low = 18.5 * height_m**2
    high = 24.5 * height_m**2
    if name == "":
        st.error("Please enter your name")

    else:
        st.subheader(f"{name}, Your BMI is: {bmi:.1f}")

        if bmi < 18.5:
            st.warning("Category: Underweight, You must eat more.")
            st.info(f"You must gain {low - weight:.1f} kg to reach the normal weight")

        elif bmi <= 24.9:
            st.success("Category: Normal")

        elif bmi <= 30:
            st.warning("Category: Overweight, You must eat less.")
            st.info(f"You must lose {weight - high:.1f} kg to reach the normal weight")

        else:
            st.error("Category: Obese, what are you doing ???")


        col1, col2 = st.columns(2)


        with col1:

            st.subheader("Your BMI")
            st.write(round(bmi, 1))

        with col2:

            st.subheader("Ideal weight")
            st.write(f"{low:.1f} - {high:.1f} kg")