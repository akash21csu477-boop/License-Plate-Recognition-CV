#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import streamlit as st
from PIL import Image
import io
import matplotlib.pyplot as plt

# --------------------------
# Indian States and Vehicle Info
# --------------------------
state_codes = {
    "AN": "Andaman and Nicobar Islands",
    "AP": "Andhra Pradesh",
    "AR": "Arunachal Pradesh",
    "AS": "Assam",
    "BR": "Bihar",
    "CH": "Chandigarh",
    "CT": "Chhattisgarh",
    "DD": "Daman and Diu",
    "DL": "Delhi",
    "DN": "Dadra and Nagar Haveli",
    "GA": "Goa",
    "GJ": "Gujarat",
    "HP": "Himachal Pradesh",
    "HR": "Haryana",
    "JH": "Jharkhand",
    "JK": "Jammu and Kashmir",
    "KA": "Karnataka",
    "KL": "Kerala",
    "LA": "Ladakh",
    "LD": "Lakshadweep",
    "MH": "Maharashtra",
    "ML": "Meghalaya",
    "MN": "Manipur",
    "MP": "Madhya Pradesh",
    "MZ": "Mizoram",
    "NL": "Nagaland",
    "OD": "Odisha",
    "PB": "Punjab",
    "PY": "Puducherry",
    "RJ": "Rajasthan",
    "SK": "Sikkim",
    "TN": "Tamil Nadu",
    "TR": "Tripura",
    "TS": "Telangana",
    "UK": "Uttarakhand",
    "UP": "Uttar Pradesh",
    "WB": "West Bengal"
}

vehicle_colors = ["white", "yellow", "black", "blue", "green"]

# --------------------------
# License Plate Explainer
# --------------------------
def explain_plate(plate, color):
    plate = plate.upper().replace(" ", "")
    output = ""
    
    if color.lower() not in vehicle_colors:
        return f"Invalid color. Choose from: {', '.join(vehicle_colors)}"
    
    plate_status = "Temporary" if color.lower() == "black" else "Permanent"
    output += f"**Plate Type:** {plate_status}\n\n"
    
    if color.lower() == "white":
        v_type = "Private"
    elif color.lower() == "yellow":
        v_type = "Commercial"
    elif color.lower() == "blue":
        v_type = "Diplomatic"
    elif color.lower() == "green":
        v_type = "Military"
    else:
        v_type = "Unknown"

    output += f"**Vehicle Type:** {v_type}\n\n"

    if plate_status == "Permanent" and v_type == "Private":
        state_code = plate[:2]
        district_code = plate[2:4]
        numeric_part = plate[4:]

        state_name = state_codes.get(state_code, "Unknown State")

        output += f"**State:** {state_name} ({state_code})\n"
        output += f"**District Number:** {district_code}\n"
        output += f"**Vehicle Number:** {numeric_part}\n\n"

        output += (
            "**Explanation:**\n"
            f"- `{state_code}` → State Code\n"
            f"- `{district_code}` → District Code\n"
            f"- `{numeric_part}` → Unique Vehicle Number\n"
        )
    return output


# --------------------------
# Streamlit App
# --------------------------
st.title("Indian License Plate Information Extractor")

# File uploader
uploaded_file = st.file_uploader("Upload Vehicle Image", type=["jpg", "jpeg", "png", "webp"])

# Show image when uploaded
if uploaded_file:
    try:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Vehicle Image", use_column_width=True)
        st.success("Image loaded successfully!")
    except Exception as e:
        st.error(f"Error loading image: {e}")

# Inputs
plate = st.text_input("Plate Number (e.g., KA01AB1234)")
color = st.selectbox("Plate Color", vehicle_colors)

# Button
if st.button("Show Plate Information"):
    if not plate:
        st.error("Please enter a plate number.")
    else:
        result = explain_plate(plate, color)
        st.markdown(result)

