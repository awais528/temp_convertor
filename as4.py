import streamlit as st

st.title("🌡️ Temperature Converter by Muhammad Awais")

# Input temperature
temp_input = st.number_input("Enter temperature:", value=0.0, step=0.1)

# Select input unit
unit_input = st.selectbox("Select input unit:", ("°C", "°F", "K"))

# Convert temperature
if unit_input == "°C":
    # Celsius to Fahrenheit and Kelvin
    fahrenheit = (temp_input * 9 / 5) + 32
    kelvin = temp_input + 273.15

elif unit_input == "°F":
    # Fahrenheit to Celsius and Kelvin
    celsius = (temp_input - 32) * 5 / 9
    kelvin = celsius + 273.15

else:  # Kelvin
    # Kelvin to Celsius and Fahrenheit
    celsius = temp_input - 273.15
    fahrenheit = (celsius * 9 / 5) + 32

# Display results
st.subheader("Converted Temperatures:")

if unit_input == "°C":
    st.write(f"**Fahrenheit:** {fahrenheit:.2f} °F")
    st.write(f"**Kelvin:** {kelvin:.2f} K")

elif unit_input == "°F":
    st.write(f"**Celsius:** {celsius:.2f} °C")
    st.write(f"**Kelvin:** {kelvin:.2f} K")

else:  # Kelvin
    st.write(f"**Celsius:** {celsius:.2f} °C")
    st.write(f"**Fahrenheit:** {fahrenheit:.2f} °F")