import streamlit as st

recommendations = {
    "plastic": "Place in Blue Recycling Bin",
    "paper": "Place in Blue Recycling Bin",
    "glass": "Place in Green Glass Recycling Bin",
    "metal": "Place in Metal Recycling Bin",
    "organic": "Place in Compost Bin"
}

st.title("AI Waste Classifier ♻️")
st.write("Upload a waste image and select its category.")
uploaded_file = st.file_uploader(
    "Upload a waste image",
    type=["jpg", "jpeg", "png", "jfif"]
)

if uploaded_file:
    st.image(uploaded_file, caption="Uploaded Image")
    waste_type = st.selectbox(
        "Select Waste Type",
        ["plastic", "paper", "glass", "metal", "organic"]
    )

    st.subheader("Prediction")
    st.success(waste_type.capitalize())

    st.subheader("Recommendation")
    st.info(recommendations[waste_type])

    
