import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Grade Manager", page_icon="🎓", layout="wide")
st.title("🎓 Student Performance Dashboard")
st.caption("Class Teacher | Academic Performance Overview")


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


grade_colors = {
    "A": "#16A34A",
    "B": "#2563EB",
    "C": "#CA8A04",
    "D": "#EA580C",
    "E": "#DC2626"
}


def highlight_grade(value):
    color = grade_colors.get(value, "#FFFFFF")
    return f"background-color: {color}; color: white; font-weight: bold;"


if "students" not in st.session_state:
    st.session_state.students = []

# Sidebar student entry form
with st.sidebar:
    st.header("👨‍🎓 Add Student")

    with st.form("student_form", clear_on_submit=True):
        name = st.text_input("Student Name")
        english = st.number_input("English", 0, 100, step=1)
        maths = st.number_input("Maths", 0, 100, step=1)
        science = st.number_input("Science", 0, 100, step=1)
        social = st.number_input("Social", 0, 100, step=1)
        tamil = st.number_input("Tamil", 0, 100, step=1)

        submit = st.form_submit_button("➕ Add Student", use_container_width=True)

        if submit:
            if name.strip() == "":
                st.error("Please enter a student name.")
            else:
                total = english + maths + science + social + tamil
                average = total / 5
                grade = get_grade(average)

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
                st.session_state.students.append(student)
                st.success(f"{name} added successfully!")

    st.divider()
    st.subheader("📌 Grading Scale")
    st.write("🟢 A : 90 – 100")
    st.write("🔵 B : 80 – Below 90")
    st.write("🟡 C : 70 – Below 80")
    st.write("🟠 D : 60 – Below 70")
    st.write("🔴 E : Below 60")

# Main dashboard
if st.session_state.students:
    df = pd.DataFrame(st.session_state.students)
    total_students = len(df)
    class_average = df["Average"].mean()
    highest = df["Average"].max()
    lowest = df["Average"].min()

    # Section 1 - Class overview
    st.subheader("📊 Class Overview")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("👨‍🎓 Total Students", total_students, border=True)
    col2.metric("📊 Class Average", f"{class_average:.2f}%", border=True)
    col3.metric("🏆 Highest Average", f"{highest:.2f}%", border=True)
    col4.metric("📉 Lowest Average", f"{lowest:.2f}%", border=True)

    # Section 2 - Subject performance
    st.divider()
    st.subheader("📚 Subject-wise Average Marks")
    subjects = ["English", "Maths", "Science", "Social", "Tamil"]
    subject_columns = st.columns(5)

    for i, subject in enumerate(subjects):
        subject_average = df[subject].mean()
        subject_columns[i].metric(subject, f"{subject_average:.2f}%", border=True)

    # Section 3 - Class topper
    st.divider()
    toppers = df.loc[df["Average"] == highest, "Name"].tolist()
    st.success(f"🏆 Class Topper: {', '.join(toppers)} | Average: {highest:.2f}%")

    # Section 4 - Student results
    st.subheader("📋 Student Results")
    selected_grade = st.selectbox("Filter by Grade", ["All", "A", "B", "C", "D", "E"])

    if selected_grade == "All":
        filtered_df = df.copy()
    else:
        filtered_df = df[df["Grade"] == selected_grade].copy()

    filtered_df = filtered_df.sort_values(by="Average", ascending=False)
    st.write(f"Showing {len(filtered_df)} students")

    styled_df = (
        filtered_df.style
        .map(highlight_grade, subset=["Grade"])
        .format({"Average": "{:.2f}"})
    )
    st.dataframe(styled_df, hide_index=True, use_container_width=True)

    csv = filtered_df.to_csv(index=False)
    st.download_button(
        label="📥 Download Student Results",
        data=csv,
        file_name="Student_Results.csv",
        mime="text/csv"
    )
else:
    st.info("👈 Please add a student using the sidebar to view the dashboard.")
