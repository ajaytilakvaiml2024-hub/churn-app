import streamlit as st
import pandas as pd
import joblib

# ==========================================
# 1. LOAD THE SAVED MODELS
# ==========================================
# We load the brain (model) and the memory (columns)
try:
    model = joblib.load('churn_model.pkl')
    model_columns = joblib.load('model_columns.pkl')
except FileNotFoundError:
    st.error("❌ Error: Model files not found. Did you run the Jupyter Notebook first?")
    st.stop()

# ==========================================
# 2. APP TITLE & LAYOUT
# ==========================================
st.set_page_config(page_title="Churn Predictor", page_icon="🔮")
st.title("🔮 Customer Churn Prediction Engine")
st.write("Enter customer details below to see the AI's prediction.")

# ==========================================
# 3. USER INPUT FORM (Sidebar)
# ==========================================
st.sidebar.header("📝 Customer Profile")

# These inputs match the columns we trained on:
# [gender, region, total_spend, support_tickets, login_count]

gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
region = st.sidebar.selectbox("Region", ["North", "South", "East", "West"])
spend = st.sidebar.number_input("Total Spend ($)", min_value=0, value=500)
tickets = st.sidebar.slider("Support Tickets (Last Month)", 0, 10, 1)
logins = st.sidebar.slider("Logins (Last Month)", 0, 50, 15)

# ==========================================
# 4. PREDICTION LOGIC
# ==========================================
if st.button("Predict Churn Risk"):
    # 1. Create a DataFrame from the input
    input_data = pd.DataFrame({
        'gender': [gender],
        'region': [region],
        'total_spend': [spend],
        'support_tickets': [tickets],
        'login_count': [logins]
    })
    
    # 2. Process the data exactly like we did in training
    # Convert 'Male'/'Female' to 0/1 using get_dummies
    input_data = pd.get_dummies(input_data)
    
    # 3. Align Columns
    # The user might pick 'Male', but the model might expect 'gender_Male' and 'gender_Female'.
    # This line ensures the input matches the model's memory perfectly.
    input_data = input_data.reindex(columns=model_columns, fill_value=0)
    
    # 4. Ask the AI
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    # ==========================================
    # 5. DISPLAY RESULTS
    # ==========================================
    st.divider()
    col1, col2 = st.columns(2)
    
    with col1:
        if prediction == 1:
            st.error("🚨 CHURN ALERT")
            st.write("This customer is likely to cancel.")
        else:
            st.success("💚 SAFE CUSTOMER")
            st.write("This customer is likely to stay.")
            
    with col2:
        st.metric(label="Churn Probability", value=f"{probability:.1%}")

    # Explanation
    if tickets > 4:
        st.warning("⚠️ Insight: High number of support tickets is the main risk factor here.")
    if logins < 3:
        st.warning("⚠️ Insight: Low login activity indicates disinterest.")
