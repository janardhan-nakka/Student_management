# NOTE:
# This is a starter template replacing the broken app.py.
# Re-add any custom UI gradually.

import streamlit as st
import pandas as pd
import plotly.express as px
from database import *

st.set_page_config(page_title="Student Management System",
                   page_icon="🎓",
                   layout="wide")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🔐 Admin Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = login(username, password)
        if user:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid Username or Password")

    st.stop()

st.sidebar.success("Logged in")
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

menu = [
    "🏠 Dashboard",
    "➕ Add Student",
    "📋 View Students",
    "✏️ Update Student",
    "🗑 Delete Student"
]

choice = st.sidebar.radio("Navigation", menu)

if choice == "🏠 Dashboard":
    st.title("🎓 Student Management System")
    c1,c2,c3 = st.columns(3)
    with c1:
        st.metric("👨‍🎓 Total Students", total_students())
    with c2:
        st.metric("🎂 Average Age", average_age())
    with c3:
        st.metric("📚 Courses", len(course_count()))

    g = gender_count()
    if g:
        dfg = pd.DataFrame(g, columns=["Gender","Students"])
        st.plotly_chart(px.pie(dfg, names="Gender", values="Students"),
                        use_container_width=True)

elif choice == "➕ Add Student":
    st.subheader("Add Student")
    name = st.text_input("Name")
    age = st.number_input("Age",1,100)
    gender = st.selectbox("Gender",["Male","Female","Other"])
    course = st.text_input("Course")
    phone = st.text_input("Phone")
    email = st.text_input("Email")
    address = st.text_area("Address")

    if st.button("Add Student"):
        add_student(name,age,gender,course,phone,email,address)
        st.success("Student Added Successfully")

elif choice == "📋 View Students":
    st.subheader("Student List")
    data = view_students()
    if data:
        df = pd.DataFrame(data,columns=["ID","Name","Age","Gender","Course","Phone","Email","Address"])
        st.dataframe(df,use_container_width=True)
    else:
        st.info("No students found.")

elif choice == "✏️ Update Student":

    st.subheader("✏️ Update Student")

    students = view_students()

    if students:

        student_ids = [student[0] for student in students]

        selected_id = st.selectbox(
            "Select Student ID",
            student_ids
        )

        selected_student = None

        for student in students:
            if student[0] == selected_id:
                selected_student = student
                break

        name = st.text_input(
            "Name",
            value=selected_student[1]
        )

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=100,
            value=selected_student[2]
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other"],
            index=["Male", "Female", "Other"].index(selected_student[3])
        )

        course = st.text_input(
            "Course",
            value=selected_student[4]
        )

        phone = st.text_input(
            "Phone",
            value=selected_student[5]
        )

        email = st.text_input(
            "Email",
            value=selected_student[6]
        )

        address = st.text_area(
            "Address",
            value=selected_student[7]
        )

        if st.button("Update Student"):

            update_student(
                selected_id,
                name,
                age,
                gender,
                course,
                phone,
                email,
                address
            )

            st.success("✅ Student Updated Successfully")

    else:
        st.warning("No Students Available")

elif choice == "🗑 Delete Student":

    st.subheader("🗑 Delete Student")

    students = view_students()

    if students:

        student_ids = [student[0] for student in students]

        selected_id = st.selectbox(
            "Select Student ID",
            student_ids
        )

        selected_student = None

        for student in students:
            if student[0] == selected_id:
                selected_student = student
                break

        st.write("### Student Details")

        st.write(f"**Name:** {selected_student[1]}")
        st.write(f"**Course:** {selected_student[4]}")
        st.write(f"**Email:** {selected_student[6]}")

        if st.button("Delete Student"):

            delete_student(selected_id)

            st.success("✅ Student Deleted Successfully")

            st.rerun()

    else:
        st.warning("No Students Available")
