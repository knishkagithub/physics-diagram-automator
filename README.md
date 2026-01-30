# Physics Diagram Automator

This project automates the generation of well-labeled physics diagrams for modified questions using the Gemini API and Matplotlib.

## How it Works
1. **Input**: The program takes an original physics question, its diagram (image), and a modified version of the question.
2. **Reasoning**: It uses Gemini 1.5 Flash to understand the changes in the physics setup.
3. **Generation**: It prompts the LLM to generate Python code using `matplotlib` to draw the diagram for the modified question.
4. **Execution**: The script automatically cleans and runs the generated code to produce a high-resolution `diagram_modified.png`.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your Google API Key:
   ```bash
   set GOOGLE_API_KEY=your_api_key_here
   ```
3. Run the generator:
   ```bash
   python main.py
   ```

## Files
- `main.py`: The core automation script.
- `original_diagram.png`: Reference image of the original question's setup.
- `reference_diagram.py`: A template/manual implementation for comparison.
- `diagram_modified.png`: The final output (generated after running `main.py`).
