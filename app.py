
import streamlit as st
import joblib

# Load model and vectorizer
try:
    model = joblib.load("language_model.joblib")
    vectorizer = joblib.load("tfidf_vectorizer.joblib")
except FileNotFoundError:
    st.error("Model or vectorizer file not found. Make sure 'language_model.joblib' and 'tfidf_vectorizer.joblib' exist.")
    st.stop()

# Streamlit interface
st.set_page_config(page_title="Language Detection", layout="centered")
st.title("🌍 Language Detection App")
st.markdown("This app predicts the language of the entered sentence.")

# Input text
example_texts = {
    "English": "Hello, how are you?",
    "French": "Bonjour, comment ça va?",
    "Spanish": "Hola, ¿cómo estás?",
    "German": "Hallo, wie geht es dir?",
    "Chinese": "你好，你怎么样？"
}

selected_example = st.selectbox("Choose an example or enter your own:", list(example_texts.values()))
custom_input = st.text_area("Or enter custom text here:")

text = custom_input if custom_input.strip() else selected_example

if st.button("Detect Language"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        X = vectorizer.transform([text])
        prediction = model.predict(X)[0]
        st.success(f"🌐 Detected Language: **{prediction}**")


import joblib
joblib.dump(model, "language_model.joblib")
