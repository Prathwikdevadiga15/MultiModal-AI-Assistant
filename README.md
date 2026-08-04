# 🖼 MultiModal AI Assistant

An intelligent **MultiModal AI Assistant** built using **Python, Streamlit, Hugging Face Transformers, and BLIP**. The assistant understands both **text and image inputs**, performs contextual reasoning, maintains conversational memory, validates responses, and generates evidence-based answers.

---

## 🚀 Features

- 📷 Image Understanding
- 📝 Image Caption Generation using BLIP
- 💬 Text-based Question Answering
- 🧠 Contextual Reasoning
- 🔄 Conversational Memory
- ✅ Evidence-Based Response Generation
- ⚠️ Ambiguity Detection & Handling
- ✔️ Response Validation
- 🎨 Interactive Streamlit Interface

---

## 🛠 Technologies Used

- Python
- Streamlit
- Hugging Face Transformers
- BLIP (Bootstrapping Language Image Pre-training)
- PyTorch
- Pillow (PIL)

---

## 📂 Project Structure

```
MultiModal-AI-Assistant/
│
├── app.py
├── image_analyzer.py
├── reasoning.py
├── memory.py
├── validator.py
├── requirements.txt
├── README.md
├── sample_images/
├── uploads/
└── models/
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Prathwikdevadiga15/MultiModal-AI-Assistant.git
```

Move into the project directory

```bash
cd MultiModal-AI-Assistant
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

or

```bash
python -m streamlit run app.py
```

---

## 📖 How It Works

1. Upload an image.
2. The BLIP model generates an image caption.
3. Enter a question related to the uploaded image.
4. The assistant combines the visual information and user query.
5. Contextual reasoning is applied to generate an appropriate response.
6. The response is validated before being displayed.
7. Conversation history is stored for future interactions.

---

## 🎯 Assignment Objectives Achieved

- ✅ Understand text and image inputs
- ✅ Analyze visual content
- ✅ Extract meaningful information
- ✅ Maintain conversational context
- ✅ Perform contextual reasoning
- ✅ Handle ambiguous queries
- ✅ Generate evidence-based responses
- ✅ Validate responses
- ✅ Interactive Streamlit application

---

## 📸 Sample Usage

**User:** What is happening in this image?

**Assistant:** The uploaded image shows a dog sitting beside a laptop on a desk. Based on the visual content, it appears the dog is indoors near a workspace.

---

## 🔮 Future Improvements

- OCR for document understanding
- Voice input support
- Multiple image comparison
- Retrieval-Augmented Generation (RAG)
- Support for larger Vision-Language Models

---

## 👨‍💻 Author

**Prathwik H Devadiga**

GitHub: https://github.com/Prathwikdevadiga15

---

⭐ If you found this project useful, please consider giving it a star.
