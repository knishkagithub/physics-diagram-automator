import os
import re
import subprocess
import PIL.Image
import google.generativeai as genai
from typing import Optional

# Configuration - Ensure GOOGLE_API_KEY is set in your environment
# Or replace with your API key directly for testing
API_KEY = os.environ.get("GOOGLE_API_KEY")

def setup_gemini():
    api_key = os.environ.get("GOOGLE_API_KEY")
    
    # Try loading from .env if not in environment
    if not api_key and os.path.exists(".env"):
        with open(".env", "r") as f:
            for line in f:
                if line.startswith("GOOGLE_API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
    
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment or .env file.")
    
    genai.configure(api_key=api_key)

def generate_diagram_code(original_q: str, modified_q: str, image_path: Optional[str] = None) -> str:
    """
    Uses Gemini 1.5 Pro/Flash to reason about the physics problem and generate 
    a high-quality Matplotlib script for the diagram.
    """
    model = genai.GenerativeModel('gemini-flash-latest')
    
    prompt = f"""
    You are a Physics Diagram Expert. Your goal is to generate Python code using 'matplotlib' 
    to create a professional, exam-ready diagram for a physics problem variation.

    --- ORIGINAL CONTEXT ---
    QUESTION: {original_q}
    (An image of the original diagram is provided for reference)

    --- NEW VARIATION ---
    QUESTION: {modified_q}

    --- REQUIREMENTS FOR THE GENERATED CODE ---
    1. Labeled Blocks: Include blocks labeled 'X' (mass $m_x$) and 'Y' (mass $m_y$).
    2. Spring: Draw a realistic spring (zigzag or coil) attached to Block Y. Label its constant '$k$'.
    3. Motion: Indicate the initial velocity of Block X with a clear arrow labeled '$v_x$'.
    4. Surface: Draw a clear horizontal surface with hatching (ticks) to represent a ground plane.
    5. Styling:
       - Use 'matplotlib.patches' for blocks.
       - Use 'matplotlib.pyplot' and 'numpy' for the spring zigzag.
       - Ensure all labels are readable and not overlapping.
    6. MATPLOTLIB TIP: When using `ax.annotate` for arrows, use `arrowprops=dict(arrowstyle='->', lw=2)` to avoid 'head_width' errors.
    7. Output: The script MUST save the plot as 'diagram_modified.png' with dpi=300.
    8. No Interactive Windows: DO NOT use 'plt.show()'. Only 'plt.savefig()'.

    --- CODE OUTPUT FORMAT ---
    - Return ONLY the executable Python code.
    - Do not include markdown code blocks (like ```python).
    - Ensure all necessary imports (matplotlib.pyplot, matplotlib.patches, numpy) are included.
    """

    content = [prompt]
    if image_path and os.path.exists(image_path):
        img = PIL.Image.open(image_path)
        content.append(img)
    
    response = model.generate_content(content)
    return response.text

def clean_code(text: str) -> str:
    """Cleans the LLM output to extract pure Python code."""
    # Remove markdown formatting if the LLM ignores instructions
    code = re.sub(r'```python\s*', '', text)
    code = re.sub(r'```\s*', '', code)
    return code.strip()

def run_generated_code(code: str, filename: str = "generated_diagram.py"):
    """Writes the code to a file and executes it."""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(code)
    
    print(f"Executing {filename}...")
    result = subprocess.run(["python", filename], capture_output=True, text=True)
    
    if result.returncode == 0:
        print("Success! 'diagram_modified.png' has been created.")
    else:
        print("Error executing generated code:")
        print(result.stderr)

def main():
    try:
        setup_gemini()
        
        orig_q = "Consider two blocks A and B of masses m1 and m2... (see original diagram)"
        mod_q = "Block X of mass m_x is moving uniformly on a frictionless surface and encounters block Y of mass m_y, which is initially at rest. A light elastic spring (spring constant k) is fixed to block Y. Find the compression when relative motion ceases."
        
        img_path = "original_diagram.png"
        
        print("Generating diagram logic via Gemini...")
        raw_code = generate_diagram_code(orig_q, mod_q, img_path)
        code = clean_code(raw_code)
        
        run_generated_code(code)
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
