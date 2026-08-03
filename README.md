<<<<<<< HEAD
Project Description

Features

Installation

Run

Models Used

Folder Structure

Screenshots
=======
# 🖼 Multi-Modal AI Assistant

An intelligent Multi-Modal AI Assistant built using Python, Streamlit, Hugging Face Transformers, and BLIP. The assistant can understand both text and image inputs, perform contextual reasoning, maintain conversational memory, and generate evidence-based responses.

## 🚀 Features

- 📷 Image Understanding
- 📝 Image Caption Generation using BLIP
- 💬 Text Question Answering
- 🧠 Contextual Reasoning
- 🔄 Conversational Memory
- ✅ Evidence-Based Response Generation
- ⚠️ Ambiguity Handling
- ✔️ Response Validation
- 🎨 Streamlit Web Interface

## 🛠 Technologies Used

- Python
- Streamlit
- Hugging Face Transformers
- BLIP Image Captioning Model
- Pillow (PIL)
- PyTorch

## 📂 Project Structure

```
MultiModal-AI-Assistant/
│
├── app.py
├── image_analyzer.py
├── reasoning.py
├── validator.py
├── memory.py
├── requirements.txt
├── README.md
├── sample_images/
├── uploads/
└── models/
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Prathwikdevadiga15/MultiModal-AI-Assistant.git
```

Move into the project directory:

```bash
cd MultiModal-AI-Assistant
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

Or:

```bash
python -m streamlit run app.py
```

## 📷 How It Works

1. Upload an image.
2. The BLIP model generates an image caption.
3. Enter a question related to the uploaded image.
4. The assistant performs contextual reasoning.
5. The system validates the response.
6. The conversation history is maintained for future interactions.

## 📌 Example

### User Question

```
What is happening in this image?
```

### Assistant Response

```
The image shows a dog sitting on a desk with a laptop. This conclusion is based on the visual information extracted from the uploaded image.
```

## 🎯 Expected Outcomes

- Understand both text and image inputs.
- Analyze visual content.
- Extract meaningful information from images.
- Maintain conversational context.
- Perform intelligent reasoning.
- Generate evidence-based responses.
- Handle ambiguous questions appropriately.
- Validate generated responses.

## 👨‍💻 Author

**Prathwik H Devadiga**

GitHub: https://github.com/Prathwikdevadiga15

---

⭐ If you found this project useful, consider giving it a star!
>>>>>>> 795e1acdd43da8d41e6ad2e07277b7af382436b3
