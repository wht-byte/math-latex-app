import streamlit as st
from PIL import Image
from pix2tex.cli import LatexOCR

# 1. Set up the page configuration
st.set_page_config(page_title="Math to LaTeX Converter", layout="centered")

st.title("📷 Math Image to LaTeX")
st.markdown("Upload an image of an equation, and this applet will generate the LaTeX string.")

# 2. Load the AI Model (Cached so it doesn't reload every time)
@st.cache_resource
def load_model():
    # This loads the Vision Transformer model
    return LatexOCR()

try:
    model = load_model()
    st.success("AI Model Loaded Successfully!")
except Exception as e:
    st.error(f"Error loading model: {e}")

# 3. File Uploader
uploaded_file = st.file_uploader("Choose an image...", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # Display the image
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Equation', use_container_width=True)

    # 4. Conversion Button
    if st.button('Generate LaTeX'):
        with st.spinner('Analyzing image...'):
            try:
                # Pass the image to the model
                latex_output = model(image)
                
                st.markdown("### Result:")
                # Display as a code block for easy copying
                st.code(latex_output, language='latex')
                
                # Render the math to verify it looks right
                st.markdown(f"**Preview:**")
                st.latex(latex_output)
                
            except Exception as e:
                st.error(f"An error occurred: {e}")

# Footer instructions
st.markdown("---")
st.markdown("*Tip: Copy the code above and paste it into Word using Toggle TeX (Alt + \\)*")