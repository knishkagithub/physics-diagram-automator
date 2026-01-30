import streamlit as st
import os
import re
import subprocess
import PIL.Image
import google.generativeai as genai
from typing import Optional
import tempfile

# Page configuration
st.set_page_config(page_title="PrepGenie Physics Diagrammer", layout="wide", page_icon="⚛️")

# Custom CSS for premium look
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
    }
    .stTextArea textarea {
        border-radius: 10px;
    }
    .status-box {
        padding: 20px;
        border-radius: 10px;
        background-color: #ffffff;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

def setup_gemini():
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key and os.path.exists(".env"):
        with open(".env", "r") as f:
            for line in f:
                if line.startswith("GOOGLE_API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
    if api_key:
        genai.configure(api_key=api_key)
        return True
    return False

def generate_diagram_code(original_q: str, modified_q: str, image_file=None) -> str:
    model = genai.GenerativeModel('gemini-flash-latest')
    
    prompt = f"""
    You are a Physics Diagram Expert. Your goal is to generate Python code using 'matplotlib' 
    to create a professional, exam-ready diagram for a physics problem variation.

    --- ORIGINAL CONTEXT ---
    QUESTION: {original_q}

    --- NEW VARIATION ---
    QUESTION: {modified_q}

    --- REQUIREMENTS ---
    1. Study the modified question and identify the objects, forces, and motion.
    2. Create a high-quality visualization using Matplotlib.
    3. Include clear labels, arrows for velocity/acceleration, and hatched surfaces for ground.
    4. COORDINATE HANDLING (CRITICAL): Ensure all coordinates (x, y) are handled as SCALAR FLOATS. 
       Do NOT try to add a float to a tuple (e.g., avoid `rect.get_xy() + 0.5`). 
       Always access individual elements like `rect.get_x()` or `rect.get_y()` before adding values.
    5. MATPLOTLIB TIP: Use `arrowprops=dict(arrowstyle='->', lw=2)` in `ax.annotate` to avoid errors.
    6. Styling: Use clean colors and ensure no label overlaps.
    7. Output: The script MUST save the plot as 'temp_diagram.png' with dpi=300.
    8. NO plt.show(). ONLY plt.savefig().

    --- CODE OUTPUT FORMAT ---
    - Return ONLY the executable Python code.
    - No markdown formatting.
    """

    content = [prompt]
    if image_file:
        img = PIL.Image.open(image_file)
        content.append(img)
    
    response = model.generate_content(content)
    return response.text

def clean_code(text: str) -> str:
    code = re.sub(r'```python\s*', '', text)
    code = re.sub(r'```\s*', '', code)
    return code.strip()

# UI Layout
st.title("⚛️ PrepGenie: Physics Diagram Automator")
st.markdown("Generate professional, well-labeled diagrams for your physics questions using AI.")

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("Input Details")
    orig_q = st.text_area("Original Question (Optional context)", 
                         placeholder="Paste the original question here...", height=100)
    
    uploaded_file = st.file_uploader("Upload Original Diagram (Optional)", type=['png', 'jpg', 'jpeg'])
    if uploaded_file:
        st.image(uploaded_file, caption="Reference Image", use_column_width=True)

    mod_q = st.text_area("Modified Question (The one you want a diagram for)", 
                        placeholder="Paste the modified question here...", height=150)
    
    generate_btn = st.button("Generate Diagram 🚀")

with col2:
    st.subheader("Output")
    if generate_btn:
        if not mod_q:
            st.error("Please enter the modified question.")
        elif not setup_gemini():
            st.error("Google API Key not found. Please set it in .env or environment variables.")
        else:
            with st.spinner("AI is reasoning and drawing..."):
                try:
                    # Clear old files
                    if os.path.exists("temp_diagram.png"):
                        os.remove("temp_diagram.png")
                    
                    code = generate_diagram_code(orig_q, mod_q, uploaded_file)
                    code = clean_code(code)
                    
                    # Log the code for debugging/transparency in UI
                    with st.expander("Show Generated Code"):
                        st.code(code, language="python")
                    
                    # Execute
                    with open("temp_gen.py", "w", encoding="utf-8") as f:
                        f.write(code)
                    
                    result = subprocess.run(["python", "temp_gen.py"], capture_output=True, text=True)
                    
                    if os.path.exists("temp_diagram.png"):
                        st.image("temp_diagram.png", caption="Generated Diagram", use_column_width=True)
                        with open("temp_diagram.png", "rb") as file:
                            st.download_button(
                                label="Download Diagram",
                                data=file,
                                file_name="physics_diagram.png",
                                mime="image/png"
                            )
                    else:
                        st.error("Code executed but no image was saved. Check the error log below.")
                        st.text_area("Error Log", result.stderr if result.stderr else "No error output, but file not found.", height=200)
                        
                except Exception as e:
                    st.error(f"Failed to generate diagram: {e}")
    else:
        st.info("Fill in the details and click Generate to see the magic.")

st.markdown("---")
st.caption("Powered by Gemini 1.5 Flash & Matplotlib")
