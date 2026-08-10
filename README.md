# 📄 AI Document Assistant

An AI-powered document assistant that allows users to upload a PDF and interact with its contents using Google's Gemini API.

Users can ask questions, summarize documents, generate quizzes, create flashcards, explain difficult concepts, and translate document content.

## 🚀 Features

- 📤 Upload PDF documents
- 📖 Extract text from PDFs
- 🔍 Ask questions about the document
- 📝 Generate document summaries
- 🧠 Generate multiple-choice quizzes
- 💡 Explain difficult concepts
- 🗂️ Generate study flashcards
- 🌐 Translate document content
- 🤖 Gemini-powered responses
- 🔒 Secure API key management using `.env`

## 🛠️ Technologies Used

- Python
- Streamlit
- PyPDF2
- Google Gemini API
- Requests
- python-dotenv

## 🔄 How It Works

```text
User uploads PDF
       ↓
PDF text is extracted
       ↓
User selects an AI feature
       ↓
Document content + instruction
       ↓
Gemini API
       ↓
AI-generated response
       ↓
Response displayed in Streamlit