from PIL import Image
from transformers import pipeline

# Load image captioning pipeline once
caption_pipeline = pipeline(
    "image-to-text",
    model="Salesforce/blip-image-captioning-base"
)

def analyze_image(image):
    """
    Analyze an uploaded image and return extracted information.
    """

    if isinstance(image, str):
        image = Image.open(image)

    caption = caption_pipeline(image)[0]["generated_text"]

    result = {
        "caption": caption,
        "objects": [],
        "confidence": "High"
    }

    # Very simple keyword extraction
    keywords = [
        "person", "man", "woman", "dog", "cat",
        "car", "bicycle", "tree", "building",
        "phone", "computer", "chair", "table",
        "ball", "bird"
    ]

    for word in keywords:
        if word in caption.lower():
            result["objects"].append(word)

    return result