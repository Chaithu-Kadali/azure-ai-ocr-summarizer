"""
AI OCR & Summarizer
-------------------
Upload an image → Extract text using Azure Computer Vision OCR →
Feed text into Azure OpenAI for summarization / translation / Q&A.
"""

import requests
import json

# ==============================
# 🔹 Namespaces / Config Placeholders
# ==============================
AZURE_CV_ENDPOINT = "https://<your-computer-vision-endpoint>.cognitiveservices.azure.com/"
AZURE_CV_KEY = "<your-computer-vision-key>"

AZURE_OPENAI_ENDPOINT = "https://<your-openai-endpoint>.openai.azure.com/"
AZURE_OPENAI_KEY = "<your-openai-key>"
AZURE_OPENAI_DEPLOYMENT = "<your-deployment-name>"   # e.g. gpt-4o-mini


# ==============================
# 🔹 OCR Service (Azure Computer Vision)
# ==============================
def extract_text_from_image(image_path: str) -> str:
    """
    Sends image to Azure Computer Vision OCR API and extracts text.
    """
    url = f"{AZURE_CV_ENDPOINT}/vision/v3.2/read/analyze"

    headers = {
        "Ocp-Apim-Subscription-Key": AZURE_CV_KEY,
        "Content-Type": "application/octet-stream"
    }

    with open(image_path, "rb") as image_file:
        response = requests.post(url, headers=headers, data=image_file)

    if response.status_code != 202:
        raise Exception(f"OCR request failed: {response.text}")

    # Poll for result
    operation_url = response.headers["Operation-Location"]

    result = {}
    while True:
        ocr_response = requests.get(operation_url, headers={"Ocp-Apim-Subscription-Key": AZURE_CV_KEY})
        result = ocr_response.json()
        if result.get("status") in ["succeeded", "failed"]:
            break

    if result["status"] == "succeeded":
        text_output = []
        for read_result in result["analyzeResult"]["readResults"]:
            for line in read_result["lines"]:
                text_output.append(line["text"])
        return "\n".join(text_output)
    else:
        return "OCR extraction failed."


# ==============================
# 🔹 OpenAI Service (Summarization / Translation / Q&A)
# ==============================
def summarize_text_with_openai(text: str, mode: str = "summary") -> str:
    """
    Sends extracted text to Azure OpenAI for processing.
    Modes: summary | translate | qna
    """
    url = f"{AZURE_OPENAI_ENDPOINT}/openai/deployments/{AZURE_OPENAI_DEPLOYMENT}/chat/completions?api-version=2023-03-15-preview"

    headers = {
        "Content-Type": "application/json",
        "api-key": AZURE_OPENAI_KEY
    }

    if mode == "summary":
        system_prompt = "Summarize the following text in a concise way."
    elif mode == "translate":
        system_prompt = "Translate the following text into Hindi."
    elif mode == "qna":
        system_prompt = "Answer questions based on the following text."
    else:
        system_prompt = "Process the text as required."

    body = {
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ]
    }

    response = requests.post(url, headers=headers, json=body)

    if response.status_code != 200:
        raise Exception(f"OpenAI request failed: {response.text}")

    result = response.json()
    return result["choices"][0]["message"]["content"]


# ==============================
# 🔹 Main Runner
# ==============================
if __name__ == "__main__":
    image_path = "sample_invoice.png"  # replace with actual image

    print("📸 Extracting text from image using Azure Computer Vision...")
    extracted_text = extract_text_from_image(image_path)
    print("\n--- Extracted Text ---")
    print(extracted_text)

    print("\n🤖 Summarizing using Azure OpenAI...")
    summary = summarize_text_with_openai(extracted_text, mode="summary")
    print("\n--- Summary ---")
    print(summary)
