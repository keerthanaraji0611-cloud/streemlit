import streamlit as st
from PIL import Image

# Page config
st.set_page_config(page_title="My Portfolio", page_icon="🌟")

# Sidebar
st.sidebar.title("Navigation")
menu = st.sidebar.radio("Go to", ["Home", "About", "Projects", "Contact"])

# Home
if menu == "Home":
    col1, col2 = st.columns(2)
    with col1:
        st.title("👩‍💻INNO_CORES")
        st.subheader("Aspiring Full Stack Developer")
        st.write("Welcome to keerthu's Streamlit portfolio!")
    with col2:
        try:
            image = Image.open("istockphoto-1047259374-1024x1024.jpg")
            st.image(image, width=200)
        except:
            st.write("Profile image not found")

# About
elif menu == "About":
    st.header("📌 About Me")
    st.write("""
    - Beginner Full Stack Developer
    - Learning Python, C, Streamlit  
    - Interested in Web & App Development  
    """)

# Projects
elif menu == "Projects":
    st.header("🛠 Projects")
    st.write("🔹 Student Feedback System")
    st.write("🔹 Travel Content App")
    st.write("🔹 GitHub Portfolio Website")

# Contact
elif menu == "Contact":
    st.header("📞 Contact Me")
    email = st.text_input("Enter your email")
    msg = st.text_area("Your message")

    if st.button("Send"):
        st.success("Message sent successfully ✅")
