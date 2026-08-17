import streamlit as st
from PIL import Image, ImageFilter
import io

st.set_page_config(page_title="照片模糊小工具", layout="centered")

st.title("照片模糊小工具")
st.caption("上传一张照片，拖动滑块调节模糊程度，然后下载结果。")

uploaded = st.file_uploader("选择照片", type=["png", "jpg", "jpeg"])

if uploaded:
    img = Image.open(uploaded)
    radius = st.slider("模糊强度", 1, 30, 5)
    blurred = img.filter(ImageFilter.GaussianBlur(radius))

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("原图")
        st.image(img)
    with col2:
        st.subheader("模糊后")
        st.image(blurred)

    buf = io.BytesIO()
    blurred.save(buf, format="PNG")
    st.download_button(
        "下载模糊后的照片",
        data=buf.getvalue(),
        file_name="blurred.png",
        mime="image/png",
    )
else:
    st.info("先在上方上传一张照片吧。")
