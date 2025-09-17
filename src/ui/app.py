import streamlit as st
import requests

st.title("Invoice Extractor via API")

api_url = "http://localhost:8000"

uploaded_file = st.file_uploader("Upload Invoice", type=["png","jpg","jpeg","tif","tiff"])

if uploaded_file:
    # Step 1: Extract all fields
    files = {"file": uploaded_file.getvalue()}
    resp = requests.post(f"{api_url}/extract", files={"file": uploaded_file})
    data = resp.json()
    parsed_fields = data["parsed_fields"]

    st.subheader("Detected Fields")
    selected_fields = st.multiselect("Pick fields to keep", options=list(parsed_fields.keys()))

    if st.button("Get Selected Fields") and selected_fields:
        selected_str = ",".join(selected_fields)
        resp2 = requests.post(
            f"{api_url}/extract-selected",
            files={"file": uploaded_file},
            data={"selected_fields": selected_str}
        )
        st.subheader("Selected Fields JSON")
        st.json(resp2.json()["selected_fields"])
