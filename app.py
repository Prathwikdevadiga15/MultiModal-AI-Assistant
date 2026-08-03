import streamlit as st
from PIL import Image

from image_analyzer import analyze_image
from reasoning import generate_response
from memory import save_message, get_history

# ==========================================
# Page Configuration
# ==========================================
st.set_page_config(
    page_title="Multi-Modal AI Assistant",
    page_icon="🖼",
    layout="wide"
)

# ==========================================
# Title
# ==========================================
st.title("🖼 Multi-Modal AI Assistant")

st.write("""
Upload an image, ask questions about it, and receive intelligent,
evidence-based responses using image understanding and conversational memory.
""")

# ==========================================
# Upload Image
# ==========================================
uploaded_image = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

image_info = None

# ==========================================
# Image Analysis
# ==========================================
if uploaded_image is not None:

    image = Image.open(uploaded_image)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    image_info = analyze_image(image)

    st.subheader("🖼 Image Caption")
    st.success(image_info["caption"])

    st.subheader("🔍 Detected Objects")

    if len(image_info["objects"]) > 0:
        st.write(image_info["objects"])
    else:
        st.write("No major objects detected.")

    st.subheader("✅ Confidence")
    st.write(image_info["confidence"])

# ==========================================
# Ask Question
# ==========================================
st.subheader("💬 Ask a Question")

question = st.text_input(
    "Enter your question about the uploaded image"
)

if st.button("Ask"):

    if image_info is None:
        st.error("Please upload an image first.")

    elif question.strip() == "":
        st.warning("Please enter a question.")

    else:

        answer = generate_response(question, image_info)

        save_message("user", question)
        save_message("assistant", answer)

        st.subheader("🤖 Assistant Response")
        st.success(answer)

# ==========================================
# Conversation History
# ==========================================
st.subheader("📝 Conversation History")

history = get_history()

if len(history) == 0:

    st.info("No conversation yet.")

else:

    for message in history:

        if message["role"] == "user":

            st.markdown(
                f"**👤 User:** {message['content']}"
            )

        else:

            st.markdown(
                f"**🤖 Assistant:** {message['content']}"
            )

# ==========================================
# Clear Conversation
# ==========================================
if st.button("Clear Conversation"):

    st.session_state.chat_history = []

    st.success("Conversation cleared.")

    st.rerun()