import re


def clean_text(text: str) -> str:
    """
    Clean PDF text before embedding.
    """

    # Remove repeated header
    text = re.sub(r"Dr\s*Khadar\s*LifeStyle", "", text, flags=re.IGNORECASE)

    # Remove standalone page numbers
    text = re.sub(r"\n\s*\d+\s*\n", "\n", text)

    # Replace multiple newlines
    text = re.sub(r"\n{2,}", "\n", text)

    # Replace multiple spaces
    text = re.sub(r"[ \t]+", " ", text)

    return text.strip()