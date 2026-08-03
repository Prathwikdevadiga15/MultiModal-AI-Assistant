from image_analyzer import analyze_image
from reasoning import generate_response

image = analyze_image("sample_images/test.jpg")

question = "What is in this image?"

response = generate_response(question, image)

print(response)