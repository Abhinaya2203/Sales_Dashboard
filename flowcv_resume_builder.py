
import streamlit as st

st.set_page_config(page_title="FlowCV Style Resume Builder", layout="wide")

st.title("📄 FlowCV Style Resume Builder")

left, right = st.columns([1, 1])

with left:
    st.header("Personal Information")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")

    summary = st.text_area("Professional Summary")

    skills = st.text_area(
        "Skills (comma separated)",
        placeholder="Python, SQL, Excel, Power BI"
    )

    st.header("Education")

    degree = st.text_input("Degree")
    college = st.text_input("College")
    year = st.text_input("Passing Year")

    st.header("Project")

    project_name = st.text_input("Project Name")
    project_desc = st.text_area("Project Description")

    photo = st.file_uploader(
        "Upload Profile Photo",
        type=["png", "jpg", "jpeg"]
    )

with right:
    st.header("Live Resume Preview")

    if photo:
        st.image(photo, width=150)

    st.markdown(f"# {name}")
    st.write(email)
    st.write(phone)

    st.subheader("Professional Summary")
    st.write(summary)

    st.subheader("Skills")
    st.write(skills)

    st.subheader("Education")
    st.write(f"**{degree}**")
    st.write(college)
    st.write(year)

    st.subheader("Projects")
    st.write(f"**{project_name}**")
    st.write(project_desc)

st.divider()

st.info("Run using: streamlit run flowcv_resume_builder.py")
