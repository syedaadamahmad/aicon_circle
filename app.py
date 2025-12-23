import streamlit as st
from streamlit.components.v1 import html

# -------------------------------------------------
# Page config
# -------------------------------------------------
st.set_page_config(
    page_title="Circle Creator",
    layout="centered"
)

# -------------------------------------------------
# Header
# -------------------------------------------------
st.title("Circle Creator")
st.write("Customize your circle with different colors and size")

# -------------------------------------------------
# Sidebar controls (manual control still works)
# -------------------------------------------------
st.sidebar.header("Circle Settings")

radius = st.sidebar.slider(
    "Radius",
    min_value=10,
    max_value=300,
    value=100,
    step=10
)

bg_color = st.sidebar.color_picker(
    "Background Color",
    value="#3498db"
)

text_color = st.sidebar.color_picker(
    "Text Color",
    value="#ffffff"
)

text_input = st.sidebar.text_input(
    "Circle Text",
    value="Circle",
    max_chars=20
)

# -------------------------------------------------
# Circle UI (HTML + JS + Blockly Listener)
# -------------------------------------------------
html(
    f"""
<!DOCTYPE html>
<html>
<head>
  <style>
    body {{
      margin: 0;
      padding: 0;
    }}

    #circle {{
      width: {radius * 2}px;
      height: {radius * 2}px;
      background-color: {bg_color};
      color: {text_color};
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: {radius // 3}px;
      font-weight: bold;
      box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
      transition: all 0.3s ease;
      margin: 50px auto;
      user-select: none;
    }}
  </style>
</head>
<body>

  <!-- Circle -->
  <div id="circle">{text_input}</div>

  <script>
    const circle = document.getElementById("circle");

    function updateCircle(c) {{
      if (!c) return;

      circle.style.width = (c.radius * 2) + "px";
      circle.style.height = (c.radius * 2) + "px";
      circle.style.backgroundColor = c.backgroundColor;
      circle.style.color = c.textColor;
      circle.style.fontSize = Math.floor(c.radius / 3) + "px";
      circle.innerText = c.text;
    }}

    // -------------------------------------------------
    // Listen for Blockly messages from parent iframe
    // -------------------------------------------------
    window.addEventListener("message", (event) => {{
      if (!event.data) return;
      if (event.data.type !== "UPDATE_CIRCLE") return;

      // 🔐 OPTIONAL: lock to your Next.js domain
      // if (event.origin !== "https://your-nextjs-domain.com") return;

      updateCircle(event.data.payload);
    }});
  </script>

</body>
</html>
""",
    height=500,
)

# -------------------------------------------------
# Sidebar info panel
# -------------------------------------------------
st.sidebar.markdown("---")
st.sidebar.subheader("Current Settings")
st.sidebar.info(
    f"""
- **Radius**: {radius}px  
- **Background Color**: {bg_color}  
- **Text Color**: {text_color}  
- **Text**: {text_input}
"""
)
