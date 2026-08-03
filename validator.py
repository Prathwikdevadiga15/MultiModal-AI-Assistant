def validate_question(question, image_info):
    """
    Validate whether the assistant can answer the question.
    """

    if image_info is None:
        return False, "Please upload an image first."

    caption = image_info["caption"].lower()

    # Questions requiring unsupported information
    unsupported = [
        "name",
        "address",
        "phone",
        "age",
        "salary",
        "owner",
        "email",
        "password",
        "identity"
    ]

    for word in unsupported:
        if word in question.lower():
            return (
                False,
                "The uploaded image does not provide enough evidence to answer that question."
            )

    # Ambiguous references
    ambiguous = ["it", "they", "this", "that"]

    if question.lower().strip() in ambiguous:
        return (
            False,
            "Your question is ambiguous. Please be more specific."
        )

    return True, ""