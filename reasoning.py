def generate_response(question, image_info):

    question = question.lower()
    caption = image_info["caption"].lower()

    # What is happening
    if "what is happening" in question or "describe" in question:
        return (
            f"The image shows {caption}. "
            "This conclusion is based on the visual information extracted from the uploaded image."
        )

    # Objects
    elif "object" in question or "visible" in question:
        objects = image_info.get("objects", [])

        if len(objects) == 0:
            return f"The detected scene is: {caption}"

        return "Detected objects: " + ", ".join(objects)

    # Who or what
    elif "who" in question or "main subject" in question:
        return f"The main subject appears to be: {caption}"

    # Evidence
    elif "evidence" in question:
        return (
            "Evidence used:\n"
            f"- Image Caption: {caption}\n"
            "- Generated using the image understanding model."
        )

    else:
        return (
            f"Based on the uploaded image, I infer that {caption}."
        )