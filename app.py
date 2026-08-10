import streamlit as st
from PyPDF2 import PdfReader
from dotenv import load_dotenv
import os
import requests


# =========================================================
# LOAD API KEY
# =========================================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


# =========================================================
# GEMINI API FUNCTION
# =========================================================

def call_gemini(prompt, api_key):

    url = (
        "https://generativelanguage.googleapis.com/"
        "v1beta/models/gemini-flash-latest:generateContent"
    )

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    }

    data = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=60
        )

        if response.status_code == 200:

            result = response.json()

            return (
                result["candidates"][0]
                ["content"]["parts"][0]["text"]
            )

        else:

            st.error(
                f"Gemini API Error: {response.status_code}"
            )

            st.code(response.text)

            return None

    except requests.exceptions.Timeout:

        st.error(
            "The Gemini request timed out. Please try again."
        )

        return None

    except requests.exceptions.RequestException as e:

        st.error(
            "Could not connect to Gemini."
        )

        st.code(str(e))

        return None

    except Exception as e:

        st.error(
            "An unexpected error occurred."
        )

        st.code(str(e))

        return None


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="📄",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("📄 AI Document Assistant")

st.write(
    "Upload a PDF and use AI to understand, summarize, "
    "and interact with your document."
)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("📚 Document Tools")

st.sidebar.write(
    "Choose what you want to do with your document."
)


# =========================================================
# PDF UPLOAD
# =========================================================

uploaded_file = st.file_uploader(
    "📤 Upload your PDF",
    type=["pdf"]
)


# =========================================================
# PROCESS PDF
# =========================================================

if uploaded_file is not None:

    st.success(
        f"Uploaded: {uploaded_file.name}"
    )

    try:

        reader = PdfReader(uploaded_file)

        document_text = ""

        for page in reader.pages:

            text = page.extract_text()

            if text:
                document_text += text + "\n"

        if not document_text.strip():

            st.error(
                "Could not extract text from this PDF. "
                "The PDF may be scanned or image-based."
            )

            st.stop()

        st.info(
            f"📖 Document loaded successfully "
            f"({len(reader.pages)} pages)"
        )

    except Exception as e:

        st.error("Unable to read the PDF.")

        st.code(str(e))

        st.stop()


    # =====================================================
    # FEATURE SELECTION
    # =====================================================

    feature = st.sidebar.selectbox(
        "Choose a feature:",
        [
            "Ask a Question",
            "Summarize Document",
            "Generate Quiz",
            "Explain Difficult Concept",
            "Generate Flashcards",
            "Translate Document"
        ]
    )


    # =====================================================
    # ASK QUESTION
    # =====================================================

    if feature == "Ask a Question":

        st.subheader("🔍 Ask a Question")

        question = st.text_input(
            "Enter your question:"
        )

        if st.button("Get Answer"):

            if not question.strip():

                st.warning(
                    "Please enter a question."
                )

            elif not api_key:

                st.error(
                    "Gemini API key not found. "
                    "Please check your .env file."
                )

            else:

                prompt = f"""
You are an AI Document Assistant.

Answer the user's question using ONLY the
information provided in the document.

Do not use outside knowledge.

If the answer cannot be found in the document,
say:

"The answer is not available in the document."

DOCUMENT:

{document_text}

USER QUESTION:

{question}
"""

                answer = call_gemini(
                    prompt,
                    api_key
                )

                if answer:

                    st.subheader("🤖 Answer")

                    st.write(answer)


    # =====================================================
    # SUMMARIZE
    # =====================================================

    elif feature == "Summarize Document":

        st.subheader("📝 Document Summary")

        if st.button("Generate Summary"):

            if not api_key:

                st.error(
                    "Gemini API key not found."
                )

            else:

                prompt = f"""
You are an AI Document Assistant.

Summarize the following document.

Use ONLY the information contained
in the document.

Provide:

1. A short overview
2. Main points
3. Important findings
4. Conclusion

DOCUMENT:

{document_text}
"""

                answer = call_gemini(
                    prompt,
                    api_key
                )

                if answer:

                    st.write(answer)


    # =====================================================
    # QUIZ
    # =====================================================

    elif feature == "Generate Quiz":

        st.subheader("🧠 Generate Quiz")

        if st.button("Generate 5 Questions"):

            if not api_key:

                st.error(
                    "Gemini API key not found."
                )

            else:

                prompt = f"""
You are an AI Document Assistant.

Create a quiz based ONLY on the
information in the document.

Generate exactly 5 multiple-choice questions.

For every question provide:

Question:
A)
B)
C)
D)

Correct Answer:

Do not use information outside the document.

DOCUMENT:

{document_text}
"""

                answer = call_gemini(
                    prompt,
                    api_key
                )

                if answer:

                    st.write(answer)


    # =====================================================
    # EXPLAIN CONCEPT
    # =====================================================

    elif feature == "Explain Difficult Concept":

        st.subheader(
            "💡 Explain a Difficult Concept"
        )

        concept = st.text_input(
            "Enter the concept you want explained:"
        )

        if st.button("Explain"):

            if not concept.strip():

                st.warning(
                    "Please enter a concept."
                )

            elif not api_key:

                st.error(
                    "Gemini API key not found."
                )

            else:

                prompt = f"""
You are an AI Document Assistant.

Explain the requested concept using
ONLY the information available in
the document.

Explain it in simple beginner-friendly
language.

If the concept is not discussed in the
document, say that it is not available
in the document.

CONCEPT:

{concept}

DOCUMENT:

{document_text}
"""

                answer = call_gemini(
                    prompt,
                    api_key
                )

                if answer:

                    st.write(answer)


    # =====================================================
    # FLASHCARDS
    # =====================================================

    elif feature == "Generate Flashcards":

        st.subheader("🗂️ Generate Flashcards")

        if st.button("Create Flashcards"):

            if not api_key:

                st.error(
                    "Gemini API key not found."
                )

            else:

                prompt = f"""
You are an AI Document Assistant.

Create 10 study flashcards using ONLY
the information in the document.

Format each flashcard as:

Flashcard 1
Question:
Answer:

Flashcard 2
Question:
Answer:

Continue until 10 flashcards are created.

DOCUMENT:

{document_text}
"""

                answer = call_gemini(
                    prompt,
                    api_key
                )

                if answer:

                    st.write(answer)


    # =====================================================
    # TRANSLATION
    # =====================================================

    elif feature == "Translate Document":

        st.subheader("🌐 Translate Document")

        language = st.selectbox(
            "Choose a language:",
            [
                "Hindi",
                "English",
                "French",
                "Spanish",
                "German",
                "Chinese",
                "Japanese"
            ]
        )

        if st.button("Translate"):

            if not api_key:

                st.error(
                    "Gemini API key not found."
                )

            else:

                prompt = f"""
Translate the following document into
{language}.

Preserve the original meaning and
structure as much as possible.

Do not add information.

DOCUMENT:

{document_text}
"""

                answer = call_gemini(
                    prompt,
                    api_key
                )

                if answer:

                    st.write(answer)


# =========================================================
# NO PDF
# =========================================================

else:

    st.info(
        "👆 Upload a PDF to get started."
    )