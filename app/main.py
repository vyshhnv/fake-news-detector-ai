import os
import sys
# add project root directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from app.model import load_model

# load model once
model = load_model()

st.set_page_config(page_title="Fake News Detector", page_icon=":newspaper:", layout="centered")


st.title("Fake News Detector")
st.write("Enter a news article to check if it's real or fake.")

text = st.text_area("News Article", height=200
                    )


if st.button("check News"):

    if text.strip()=="":
        st.warning("Enter some text.")
    else:
        with st.spinner("Analyzing..."):
            result =model(text)[0]
            label = result["label"].upper()
            score =round(result["score"]*100,2)

            if "FAKE" in label or "label_0" in label:
    
                st.error(f"❌ Fake News ({score}%)")

            else:
                st.success(f"✅ Real News ({score}%)")

    
