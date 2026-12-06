import base64
import io
import mimetypes
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq
from PIL import Image


# Load API keys from the .env file located alongside this script
load_dotenv(Path(__file__).parent / ".env")


# Infer MIME type from file extension so the API knows the image format
def get_media_type(filepath, fallback="image/png"):
    media_type, _ = mimetypes.guess_type(filepath)
    return media_type or fallback


def encode_file(filepath):
    """Encode an image as a base64 JPEG string, resized to 512px max."""
    # Resize and convert to JPEG to reduce payload size for the vision API
    try:
        img = Image.open(filepath)
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")
        img.thumbnail((512, 512))
        buffer = io.BytesIO()
        img.save(buffer, format="JPEG", quality=85)
        return base64.b64encode(buffer.getvalue()).decode("utf-8")
    # Fallback: send raw bytes if Pillow can't process the file
    except Exception:
        with open(filepath, "rb") as file:
            return base64.b64encode(file.read()).decode("utf-8")


def brain_of_the_doctor(patient_text, image_filepath=None):

    if not image_filepath:
        raise ValueError("Image file is required.")

    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set.")

    client = Groq(api_key=api_key)

    image_data = encode_file(image_filepath)

    media_type = get_media_type(image_filepath, "image/png")

    # System prompt forces a structured 5-section response wrapped in
    # <FINAL_RESPONSE> tags so we can reliably extract it during post-processing
    system_prompt = """You are a medical AI skin care assistant. 
You may use a scratchpad to analyze the image and draft your response, but you MUST provide your final consultation at the very end wrapped exactly in <FINAL_RESPONSE> and </FINAL_RESPONSE> tags.

REQUIRED RESPONSE STRUCTURE (Inside <FINAL_RESPONSE>):
1. Disclaimer: State that AI is not a doctor and cannot diagnose.
2. Observation: Describe in detail what you see and what it may be.
3. Treatment Plan (Solutions): Suggest specific ingredients or treatments and explain why they help.
4. Routine: Detail a step-by-step basic skincare routine.
5. Important Things to Avoid: Explain what to avoid (e.g., picking pimples, harsh scrubs) and when to see a dermatologist.

FORMATTING REQUIREMENTS FOR FINAL RESPONSE:
- Do NOT use double asterisks (**) anywhere.
- Do NOT output Markdown bold formatting.
- Your final response must begin exactly with "1. Disclaimer" and contain ONLY the 5 sections. Do not include introductory text.
- Keep the final response around 250-300 words.
"""

    prompt = f"Patient question: {patient_text}\n\nProvide your analysis and then output the final consultation wrapped in <FINAL_RESPONSE> tags."

    # Send text + base64 image to Groq's multimodal vision model
    response = client.chat.completions.create(
        model=os.environ.get("GROQ_MODEL", "qwen/qwen3.8-27b"),
        max_completion_tokens=800,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": prompt
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": (
                                f"data:{media_type};base64,"
                                f"{image_data}"
                            )
                        }
                    }
                ]
            }
        ]
    )

    content = response.choices[0].message.content

    # Strip scratchpad / chain-of-thought and keep only the final consultation.
    # Fallback: if the model forgot the tags, extract everything from "1. Disclaimer" onward.
    if "<FINAL_RESPONSE>" in content:
        content = content.split("<FINAL_RESPONSE>")[-1]
        if "</FINAL_RESPONSE>" in content:
            content = content.split("</FINAL_RESPONSE>")[0]
    elif "1. Disclaimer" in content:
        content = "1. Disclaimer" + content.split("1. Disclaimer")[-1]

    return content.strip()


if __name__ == "__main__":
    folder = os.path.dirname(__file__)
    image_path = os.path.join(folder, "test-image.png")
    patient_text = (
        "What do you see in this image? "
        "Please give me general skincare advice."
    )
    result = brain_of_the_doctor(
        patient_text=patient_text,
        image_filepath=image_path
    )
    print("\nDoctor's Response:")
    print(result)
