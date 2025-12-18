import streamlit as st

st.set_page_config(page_title="Circle Creator", layout="centered")

st.title("Circle Creator")
st.write("Customize your circle with different colors and size")

# Sidebar controls
st.sidebar.header("Circle Settings")

radius = st.sidebar.slider("Radius", min_value=10, max_value=300, value=100, step=10)
bg_color = st.sidebar.color_picker("Background Color", value="#3498db")
text_color = st.sidebar.color_picker("Text Color", value="#ffffff")
text_input = st.sidebar.text_input("Circle Text", value="Circle", max_chars=20)

# Create HTML/CSS for the circle
circle_html = f"""
<div style="display: flex; justify-content: center; align-items: center; margin-top: 50px;">
    <div style="
        width: {radius*2}px;
        height: {radius*2}px;
        background-color: {bg_color};
        border-radius: 50%;
        display: flex;
        justify-content: center;
        align-items: center;
        font-size: {radius//3}px;
        font-weight: bold;
        color: {text_color};
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    ">
        {text_input}
    </div>
</div>
"""

# Display the circle
st.markdown(circle_html, unsafe_allow_html=True)

# Display current settings
st.sidebar.markdown("---")
st.sidebar.subheader("Current Settings")
st.sidebar.info(f"""
- **Radius**: {radius}px
- **Background Color**: {bg_color}
- **Text Color**: {text_color}
- **Text**: {text_input}
""")
