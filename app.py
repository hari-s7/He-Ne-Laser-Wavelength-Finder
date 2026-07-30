import streamlit as st
import math

st.set_page_config(page_title="He-Ne Laser")

st.title("He-Ne Laser")
st.write("This website is created by Hariprasad S.")


x = st.number_input("Enter the value of Xm", value=0.0)
D = st.number_input("Enter the value of Distance(D)", value=0.0)
m = st.number_input("Enter the value Order (m)", value=0.0)
# Calculate Button
if st.button("Calculate"):
    result = x/(math.sqrt(x**2+D**2))
    ld = result/(1.96*(10**4)*m)
    st.success(f"Sin Θ: {result} and Wavelength = {ld}")
