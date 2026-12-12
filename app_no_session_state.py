import streamlit as st
import pandas as pd

st.title("🎓 Student Grade Manager")

# Function to calculate grade
def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "E"


# Initialize normal student list
students = []


# Student entry form
st.subheader("Add Student")

with st.form("student_form", clear_on_submit=True):

    name = st.text_input("Enter Student Name")

    col1, col2, col3 = st.columns(3)

    with col1:
        english = st.number_input("English", 0, 100, step=1)
        maths = st.number_input("Maths", 0, 100, step=1)

    with col2:
        science = st.number_input("Science", 0, 100, step=1)
        social = st.number_input("Social", 0, 100, step=1)

    with col3:
        tamil = st.number_input("Tamil", 0, 100, step=1)

    submit = st.form_submit_button("Add Student")

    if submit:

        if name.strip() == "":
            st.error("Please enter a student name.")

        else:

            # Calculate total and average
            total = english + maths + science + social + tamil

            average = total / 5

            grade = get_grade(average)

            # Create student dictionary
            student = {
                "Name": name.strip(),
                "English": english,
                "Maths": maths,
                "Science": science,
                "Social": social,
                "Tamil": tamil,
                "Total": total,
                "Average": round(average, 2),
                "Grade": grade
            }

            # Append to normal list
            students.append(student)

            st.success(f"{name} added successfully!")


# Display student results
if students:

    df = pd.DataFrame(students)

    st.subheader("📋 Student Results")

    st.dataframe(df, hide_index=True)

    # Calculate class statistics
    class_average = df["Average"].mean()
    highest = df["Average"].max()
    lowest = df["Average"].min()

    st.subheader("📊 Class Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", len(df))
    col2.metric("Class Average", f"{class_average:.2f}")
    col3.metric("Highest Average", f"{highest:.2f}")
    col4.metric("Lowest Average", f"{lowest:.2f}")

else:
    st.info("No students added yet.")