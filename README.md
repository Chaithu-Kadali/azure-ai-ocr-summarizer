# 📸 Azure AI OCR Summarizer

AI-powered OCR app using **Azure Computer Vision** to extract text from images, and **Azure OpenAI** to summarize, translate, or answer questions on the extracted content.

---

## 🚀 Features
- Extract text from images/PDFs using Azure Computer Vision (OCR).
- Summarize extracted text for quick understanding.
- Translate extracted text into other languages.
- Ask questions (Q&A) based on extracted content.

---

## 📂 Project Structure
ai-ocr-summarizer/
│── main.py # Core implementation (OCR + OpenAI)
│── setup.md # Setup & configuration guide
│── .gitignore
│── README.md

yaml
Copy code

---

## 🛠️ Setup

1. Clone the repo:
   ```bash
   git clone https://github.com/<your-username>/azure-ai-ocr-summarizer.git
   cd azure-ai-ocr-summarizer
Install dependencies:

bash
Copy code
pip install requests
Configure your Azure keys and endpoints inside main.py:

python
Copy code
AZURE_CV_ENDPOINT = "https://<your-computer-vision-endpoint>.cognitiveservices.azure.com/"
AZURE_CV_KEY = "<your-computer-vision-key>"

AZURE_OPENAI_ENDPOINT = "https://<your-openai-endpoint>.openai.azure.com/"
AZURE_OPENAI_KEY = "<your-openai-key>"
AZURE_OPENAI_DEPLOYMENT = "<your-deployment-name>"
▶️ Run the App
bash
Copy code
python main.py
📖 Example Workflow
Upload an image (e.g., invoice, receipt, document).

Extracted text is processed via OCR.

AI (Azure OpenAI) summarizes or translates the extracted content.

Optionally, ask questions about the document.

