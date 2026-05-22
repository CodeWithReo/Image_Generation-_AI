import streamlit as st
from huggingface_hub import InferenceClient
from PIL import Image
import datetime
import os

client=InferenceClient(token=os.getenv("HF_TOKEN"))
MODELS="stabilityai/stable-diffusion-xl-base-1.0"
# define page title
st.set_page_config(page_title="Image Generator")
st.title("✳️Image Generator✳️")
prompt=st.text_input("Enter what do you want to generate ...")
if st.button("Generate Image"):
    with st.spinner("Generating image..."):
        image=client.text_to_image(prompt,model=MODELS)
        st.image(image,caption=prompt)
        image.save("myimage.png")
        st.success("Image generated Sucessfully and saved as myimage.png")
        
