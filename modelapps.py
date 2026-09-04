import streamlit as st
import joblib
import numpy as np
import pandas as pd

# Load the trained pipeline using joblib
pipeline = joblib.load(r'C:\Users\Swan\Downloads\sales_pipeline_model.pkl')

st.set_page_config(page_title="🛒 Sales Category Predictor")
st.title("🛍️ Supermarket Sales Category Prediction")

# Input fields for user
st.header("Enter Sale Details")

# Feature inputs
branch = st.selectbox("Branch", options=["A", "B", "C"])
city = st.selectbox("City", options=["Yangon", "Naypyitaw", "Mandalay"])
customer_type = st.selectbox("Customer Type", options=["Member", "Normal"])
gender = st.selectbox("Gender", options=["Male", "Female"])
product_line = st.selectbox("Product Line", options=[
    "Health and beauty", "Electronic accessories", "Home and lifestyle",
    "Sports and travel", "Food and beverages", "Fashion accessories"
])
unit_price = st.number_input("Unit Price", min_value=0.0, max_value=100.0, step=0.1)
quantity = st.slider("Quantity", 1, 10)
rating = st.slider("Customer Rating", 1.0, 10.0, step=0.1)

# 🟨 Define total category function
def categorize_total(value):
    if value < 100:
        return "Low"
    elif value < 300:
        return "Medium"
    else:
        return "High"

# Calculate total and category
total = unit_price * quantity
total_category = categorize_total(total)

# Prepare input DataFrame
input_df = pd.DataFrame([{
    'Branch': branch,
    'City': city,
    'Customer type': customer_type,
    'Gender': gender,
    'Product line': product_line,
    'Unit price': unit_price,
    'Quantity': quantity,
    'Rating': rating,
    'Total': total  # Include only if your pipeline expects it
}])

# Show calculated values
st.write(f"🧾 **Calculated Total:** {total:.2f}")
st.write(f"📊 **Total Category:** {total_category}")

# Predict
if st.button("Predict Sales Category"):
    prediction = pipeline.predict(input_df)
    st.success(f"✅ Predicted Sales Category: **{prediction[0]}**")
