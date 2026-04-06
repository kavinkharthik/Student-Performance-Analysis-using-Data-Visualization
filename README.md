# Student Performance Analysis using Data Visualization

A micro project that analyzes student academic performance using data visualization and machine learning techniques. Built with Python, Pandas, Matplotlib, Scikit-learn, and Streamlit.

---

## 📌 Project Overview

This project analyzes the relationship between study hours, attendance, assignment marks, and final exam marks of students. It uses:
- **Data Visualization** – Scatter Plot, Histogram, Bar Chart, Pie Chart
- **Machine Learning** – Linear Regression to predict student marks
- **Frontend GUI** – Streamlit web interface for interactive predictions

---

## 📁 Project Structure

```
dv/
│
├── student_performance.csv   # Dataset (50 student records)
├── model.py                  # ML model training script
├── model.pkl                 # Saved trained model (generated after running model.py)
├── app.py                    # Streamlit frontend application
├── requirements.txt          # Required Python libraries
└── README.md                 # Project documentation
```

---

## 📊 Dataset Description

The dataset contains 50 student records with the following attributes:

| Column             | Description                          |
|--------------------|--------------------------------------|
| `Student`          | Unique student ID                    |
| `Study_Hours`      | Number of hours studied per day      |
| `Attendance`       | Class attendance percentage (0–100)  |
| `Assignment_Marks` | Marks obtained in assignments (0–100)|
| `Marks`            | Final exam marks – Target variable   |

---

## 🚀 How to Run the Project

### Step 1 – Install Dependencies
```bash
python -m pip install pandas scikit-learn matplotlib streamlit
```

### Step 2 – Train the Machine Learning Model
```bash
python model.py
```
This will train a Linear Regression model and save it as `model.pkl`.

### Step 3 – Launch the Streamlit App
```bash
python -m streamlit run app.py
```
Open your browser and go to: **http://localhost:8501**

---

## 🖥️ App Features

The Streamlit app has 3 tabs:

### 📋 Tab 1 – Data View
- Displays the student performance dataset
- Shows total number of records

### 📈 Tab 2 – Visualizations
- **Scatter Plot** – Study Hours vs Marks (positive correlation)
- **Histogram** – Distribution of marks across all students
- **Bar Chart** – Marks of the first 10 students
- **Pie Chart** – Performance distribution (High / Medium / Low)

### 🎯 Tab 3 – Predict Marks
- Enter Study Hours, Attendance %, and Assignment Marks
- Click **Predict Marks** to get:
  - Predicted final marks
  - Performance category: **Fail / Pass / Good / Excellent**

---

## 🤖 Machine Learning Model

- **Algorithm**: Linear Regression
- **Features Used**: Study Hours, Attendance, Assignment Marks
- **Target Variable**: Marks
- **Train/Test Split**: 70% / 30%
- **Model Accuracy (R² Score)**: ~0.9966 (99.66%)

---

## 📚 Libraries Used

| Library       | Purpose                          |
|---------------|----------------------------------|
| `pandas`      | Data loading and preprocessing   |
| `matplotlib`  | Data visualization / charts      |
| `scikit-learn`| Machine learning model           |
| `streamlit`   | Frontend GUI interface           |
| `pickle`      | Saving and loading the ML model  |

---

## 📈 Results

- Students who study more hours tend to score higher marks
- Attendance has a strong positive impact on performance
- Assignment marks also influence final exam marks
- The Linear Regression model achieved **99.66% accuracy** on test data

---

## 🔮 Future Improvements

- Use a larger, real-world dataset
- Add more features like internal marks, extracurricular activities
- Try advanced algorithms (Random Forest, SVM)
- Deploy the application as a public web app

---

## 📖 References

- [Kaggle – Student Performance Dataset](https://www.kaggle.com/)
- [Pandas Documentation](https://pandas.pydata.org/)
- [Matplotlib Documentation](https://matplotlib.org/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Streamlit Documentation](https://streamlit.io/)

---

## 👤 Author

**Kavin Kharthik**  
Micro Project – Student Performance Analysis using Data Visualization
