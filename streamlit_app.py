import streamlit as st
import os

st.set_page_config(page_title="Video QC Automation", layout="centered")
st.title("🎬 Video QC Automation Tool")

video_file = st.file_uploader("Upload your video (.mp4)", type=["mp4", "mov", "mp3"])
script_file = st.file_uploader("Upload the script (.txt)", type=["txt"])


if video_file and script_file:
    with open(f"/tmp/{video_file.name}", "wb") as f:
        f.write(video_file.getbuffer())
    with open(f"/tmp/{script_file.name}", "wb") as f:
        f.write(script_file.getbuffer())

    st.success("✅ Files uploaded. Ready for QC processing.")
    st.button("🔍 Start Processing (coming soon)", disabled=True)
else:
    st.info("Please upload both video and script.")
 