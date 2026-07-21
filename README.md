# 📄 AI Document Q&A using Hugging Face LLM

A lightweight, locally running AI-powered Document Question Answering application that allows users to upload PDF documents and ask natural-language questions about their content.

The project uses a small instruction-tuned Large Language Model (LLM) from Hugging Face, enabling local inference without relying on paid cloud-based LLM APIs. A Streamlit-based interface provides a simple and interactive way to upload documents and receive AI-generated answers.

> **Current Status:** Foundational version completed. Future enhancements will include text chunking, embeddings, vector databases, semantic retrieval, and a complete RAG pipeline.

---

## 🚀 Features

* 📄 Upload PDF documents through a web interface
* 🔍 Extract text from PDF files
* 🤖 Run a lightweight Hugging Face LLM locally
* 💬 Ask natural-language questions about uploaded documents
* 🧠 Generate document-grounded answers using structured prompts
* 🖥️ Interactive Streamlit web interface
* ⚡ Lightweight architecture suitable for experimentation on systems with limited hardware resources
* 🔌 Designed for future RAG pipeline integration

---

## 🏗️ Current Architecture

```text
                    User
                      │
                      ▼
              ┌───────────────┐
              │  Streamlit UI │
              └───────────────┘
                      │
                      │ Upload PDF
                      ▼
              ┌───────────────┐
              │ PDF Processing │
              │  (pypdf)      │
              └───────────────┘
                      │
                      │ Extract Text
                      ▼
              ┌───────────────┐
              │    Document   │
              │     Text      │
              └───────────────┘
                      │
                      │ + User Question
                      ▼
              ┌───────────────┐
              │ Prompt Builder│
              └───────────────┘
                      │
                      ▼
              ┌───────────────┐
              │ Hugging Face  │
              │     LLM       │
              └───────────────┘
                      │
                      ▼
              ┌───────────────┐
              │ Generated     │
              │ Answer        │
              └───────────────┘
                      │
                      ▼
              ┌───────────────┐
              │  Streamlit UI │
              └───────────────┘
```

---

## 📂 Project Structure

```text
AI-Document-QA/
│
├── venv/
│
├── uploads/
│   └── sample.pdf
│
├── app.py
├── config.py
├── llm.py
├── pdf_reader.py
├── prompt.py
│
├── test_pdf.py
├── test_document.py
│
├── requirements.txt
└── README.md
```

---

## 📌 File Description

| File               | Description                                                               |
| ------------------ | ------------------------------------------------------------------------- |
| `app.py`           | Main Streamlit application and user interface                             |
| `config.py`        | Stores model configuration and generation parameters                      |
| `llm.py`           | Loads the Hugging Face tokenizer and LLM and handles text generation      |
| `pdf_reader.py`    | Extracts text from uploaded PDF documents                                 |
| `prompt.py`        | Creates structured prompts containing document context and user questions |
| `test_pdf.py`      | Tests PDF text extraction functionality                                   |
| `test_document.py` | Tests document-based question answering from the terminal                 |
| `requirements.txt` | Contains all Python dependencies                                          |
| `uploads/`         | Stores uploaded PDF documents                                             |

---

# 🛠️ Technology Stack

### Programming Language

* Python

### LLM & AI

* Hugging Face Transformers
* Qwen2.5-0.5B-Instruct
* PyTorch
* Local LLM Inference
* Prompt Engineering

### Document Processing

* pypdf

### Frontend / UI

* Streamlit

### Development Tools

* VS Code
* Python Virtual Environment
* Git / GitHub

---

# ⚙️ Installation and Setup

## 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate to the project:

```bash
cd AI-Document-QA
```

---

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If you haven't generated `requirements.txt` yet, install the main dependencies:

```bash
pip install transformers torch streamlit pypdf
```

Then generate the requirements file:

```bash
pip freeze > requirements.txt
```

---

# 🤖 Hugging Face Model

The project currently uses:

```text
Qwen/Qwen2.5-0.5B-Instruct
```

The model is loaded using Hugging Face Transformers:

```python
from transformers import AutoTokenizer
from transformers import AutoModelForCausalLM
```

The tokenizer and model are automatically downloaded from Hugging Face the first time the application is executed.

The model is then cached locally for subsequent runs.

No Hugging Face API key is required for downloading and using this public model.

---

# ▶️ Running the Application

Start the Streamlit application with:

```bash
streamlit run app.py
```

The application will open in your browser.

If it doesn't open automatically, navigate to:

```text
http://localhost:8501
```

---

# 💡 How to Use

### Step 1

Launch the application:

```bash
streamlit run app.py
```

### Step 2

Upload a PDF document using the file uploader.

### Step 3

The application extracts text from the PDF using `pypdf`.

### Step 4

Enter a question related to the uploaded document.

Example:

```text
What is an operating system?
```

### Step 5

Click:

```text
Get Answer
```

### Step 6

The extracted document content and user question are passed to the prompt builder.

The resulting prompt is sent to the local Hugging Face LLM.

### Step 7

The generated answer is displayed in the Streamlit interface.

---

# 🔄 Application Workflow

```text
User Uploads PDF
       │
       ▼
PDF Saved Locally
       │
       ▼
Text Extracted using pypdf
       │
       ▼
Document Context Created
       │
       ▼
User Enters Question
       │
       ▼
Prompt Builder
       │
       ▼
Tokenizer
       │
       ▼
Qwen2.5-0.5B-Instruct
       │
       ▼
Text Generation
       │
       ▼
Answer Decoded
       │
       ▼
Answer Displayed in Streamlit
```

---

# 🧠 Prompt Engineering

The application uses structured prompts to provide the LLM with document context and instructions.

The basic structure is:

```text
You are a helpful AI assistant.

Answer the user's question using ONLY the information
provided in the context below.

If the answer cannot be found in the context,
say:

"I could not find that information in the document."

Context:

<Extracted PDF Text>

Question:

<User Question>

Answer:
```

This approach attempts to keep the model's answer grounded in the uploaded document rather than treating the question as a general knowledge query.

---

# ⚠️ Current Limitations

The current version is intentionally lightweight and serves as the foundation for a more advanced document intelligence system.

### 1. Large Documents

The complete extracted document is currently passed to the LLM as context.

For large PDFs, this can exceed the model's context window.

### 2. No Semantic Retrieval

The application does not yet use embeddings or semantic similarity to identify the most relevant sections of a document.

### 3. No Vector Database

Documents are not currently indexed in a vector database.

### 4. Scanned PDFs

Image-based or scanned PDFs may not produce usable text with `pypdf`.

OCR support is not currently implemented.

### 5. Basic Frontend

The current Streamlit interface is intentionally simple and can be enhanced with a more polished UI.

### 6. Single-Document Context

The current application is primarily designed around processing one uploaded document at a time.

---

# 🔮 Future Enhancements

The project is designed to evolve into a complete Retrieval-Augmented Generation (RAG) application.

## Planned Architecture

```text
PDF Upload
    │
    ▼
Text Extraction
    │
    ▼
Text Cleaning
    │
    ▼
Document Chunking
    │
    ▼
Embedding Model
    │
    ▼
Vector Database
    │
    ▼
User Question
    │
    ▼
Question Embedding
    │
    ▼
Semantic Similarity Search
    │
    ▼
Retrieve Relevant Chunks
    │
    ▼
Prompt Construction
    │
    ▼
Hugging Face LLM
    │
    ▼
Grounded Answer
```

### Planned Improvements

* ✂️ Text chunking and overlapping chunks
* 🧠 Sentence embeddings
* 🔎 Semantic search
* 🗄️ Vector database integration
* 🔗 Complete RAG pipeline
* 📚 Multiple PDF support
* 💬 Conversational chat history
* 🔍 Source citation and document references
* 📑 Page-level source tracking
* 🖼️ OCR support for scanned PDFs
* ⚡ Performance optimization
* 🐳 Docker containerization
* 🔌 Backend API using FastAPI
* 🎨 Improved frontend using React or an enhanced Streamlit interface
* ☁️ Cloud deployment

---

# 📚 Learning Outcomes

Through this project, the following concepts were explored:

* Hugging Face Model Hub
* Transformer-based language models
* Tokenization
* Local LLM inference
* PyTorch
* Instruction-tuned LLMs
* Prompt engineering
* PDF text extraction
* Document-grounded question answering
* Streamlit application development
* Modular Python project architecture

Future development will extend these concepts into:

* Embeddings
* Vector databases
* Semantic retrieval
* Retrieval-Augmented Generation (RAG)
* LLM application architecture

---

# 🎯 Project Objective

The primary objective of this project is to understand the fundamentals of building a lightweight, locally running LLM-powered application and gradually evolve it into a scalable document intelligence system.

The project follows an incremental development approach, starting with direct document-to-LLM question answering and progressing toward a complete RAG architecture with semantic retrieval.

---

## 👩‍💻 Author

**Tanisha Sati**

Built as a learning and experimentation project focused on:

* Generative AI
* Large Language Models
* Hugging Face
* Local LLMs
* RAG
* AI Application Development
