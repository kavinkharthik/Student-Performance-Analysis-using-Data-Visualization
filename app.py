import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import pickle
import os

# Set page config
st.set_page_config(page_title="Student Performance Analysis", layout="wide")

# App title
st.title("Student Performance Analysis using Data Visualization")

# Check if model exists
model_path = "model.pkl"
if os.path.exists(model_path):
    model = pickle.load(open(model_path, "rb"))
else:
    st.error("Model file not found! Please run `python model.py` first.")
    model = None

# Load dataset
@st.cache_data
def load_data():
    try:
        data = pd.read_csv("student_performance.csv")
        return data
    except Exception as e:
        st.error(f"Could not load data: {e}")
        return pd.DataFrame()

data = load_data()

# Tab layout
tab1, tab2, tab3 = st.tabs(["Data View", "Visualizations", "Predict Marks"])

# --- Tab 1: Data View ---
with tab1:
    st.subheader("Dataset Preview")
    if not data.empty:
        st.dataframe(data.head(20))
        st.write(f"Total records: {len(data)}")
    else:
        st.write("No data available.")

# --- Tab 2: Visualizations ---
with tab2:
    st.subheader("Exploratory Data Analysis")
    
    if not data.empty:
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Scatter Plot: Study Hours vs Marks**")
            fig1, ax1 = plt.subplots()
            ax1.scatter(data["Study_Hours"], data["Marks"], color="blue")
            ax1.set_xlabel("Study Hours")
            ax1.set_ylabel("Marks")
            st.pyplot(fig1)
            
            st.write("**Bar Chart: Top 10 Students**")
            fig3, ax3 = plt.subplots()
            ax3.bar(data["Student"].head(10).astype(str), data["Marks"].head(10), color="orange")
            ax3.set_xlabel("Student ID (First 10)")
            ax3.set_ylabel("Marks")
            st.pyplot(fig3)
            
        with col2:
            st.write("**Histogram: Marks Distribution**")
            fig2, ax2 = plt.subplots()
            ax2.hist(data["Marks"], bins=10, color="green", edgecolor='black')
            ax2.set_xlabel("Marks")
            ax2.set_ylabel("Frequency")
            st.pyplot(fig2)
            
            st.write("**Pie Chart: Performance Levels**")
            high = len(data[data["Marks"] >= 75])
            medium = len(data[(data["Marks"] >= 50) & (data["Marks"] < 75)])
            low = len(data[data["Marks"] < 50])
            
            fig4, ax4 = plt.subplots()
            ax4.pie([high, medium, low], labels=["High (>=75)", "Medium (50-74)", "Low (<50)"], 
                    autopct="%1.1f%%", colors=["#2ECC71", "#F1C40F", "#E74C3C"])
            ax4.axis("equal")
            st.pyplot(fig4)
    else:
        st.write("No data available for visualization.")

# --- Tab 3: Predict Marks ---
with tab3:
    st.subheader("Predict Student Marks")
    st.markdown("Enter the student details to predict their final marks based on our Machine Learning model.")
    
    with st.form("prediction_form"):
        hours = st.number_input("Enter Study Hours (0-24)", min_value=0.0, max_value=24.0, value=5.0, step=0.5)
        attendance = st.number_input("Enter Attendance Percentage (0-100)", min_value=0.0, max_value=100.0, value=80.0, step=1.0)
        assignment = st.number_input("Enter Assignment Marks (0-100)", min_value=0.0, max_value=100.0, value=75.0, step=1.0)
        
        submit = st.form_submit_button("Predict Marks")
        
        if submit:
            if model is not None:
                # Prediction
                prediction = model.predict([[hours, attendance, assignment]])
                predicted_mark = round(prediction[0], 2)
                
                # Performance Category
                if predicted_mark >= 75:
                    category = "Excellent"
                    color = "green"
                elif predicted_mark >= 50:
                    category = "Good"
                    color = "orange"
                elif predicted_mark >= 35:
                    category = "Pass"
                    color = "yellow"
                else:
                    category = "Fail"
                    color = "red"
                
                st.success(f"### Predicted Marks: {predicted_mark}")
                st.markdown(f"### Performance Category: <span style='color:{color}'>{category}</span>", unsafe_allow_html=True)
            else:
                st.error("Model is not loaded. Cannot predict.")
