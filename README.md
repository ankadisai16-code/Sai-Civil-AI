# 🏗️ Sai Civil AI

### Intelligent Construction Assistant using Generative AI and RAG

## Project Overview

Sai Civil AI is an AI-powered construction assistant that combines Retrieval-Augmented Generation (RAG) with civil engineering material and cost estimation tools.

The application enables users to upload construction documents, ask natural-language questions and calculate preliminary concrete material requirements.

## Key Features

- Dynamic PDF upload and text extraction
- Text chunking with overlap
- Vector embeddings and semantic search
- Local LLM integration using Qwen and Ollama
- Context-based question answering
- Prompt engineering to reduce hallucinations
- Chat history using Streamlit session state
- Model and embedding caching
- Concrete material and cost calculator
- Interactive web interface

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web interface |
| PyPDF | PDF text extraction |
| Sentence Transformers | Vector embeddings |
| Scikit-learn | Cosine similarity |
| Qwen 2.5 1.5B | Large language model |
| Ollama | Local LLM execution |

## System Architecture

```mermaid
flowchart TD
    A[PDF Upload] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[Vector Embeddings]
    E[User Question] --> F[Question Embedding]
    D --> G[Cosine Similarity Search]
    F --> G
    G --> H[Relevant Context]
    H --> I[Qwen LLM via Ollama]
    E --> I
    I --> J[AI Response]
```

## Installation

Install Python and Ollama on your computer.

Clone the repository:

```bash
git clone https://github.com/ankadisai16-code/Sai-Civil-AI.git
cd Sai-Civil-AI
```

Install the required Python libraries:

```bash
python -m pip install -r requirements.txt
```

Download the language model:

```bash
ollama pull qwen2.5:1.5b
```

Ensure Ollama is running and launch the application:

```bash
python -m streamlit run streamlit_app.py
```

Open http://localhost:8501 in your browser.

## Construction Calculator

The calculator provides preliminary estimates for:

- Concrete volume
- Cement bags
- Sand quantity
- Aggregate quantity
- Material cost

The calculations use a nominal 1:1.5:3 concrete mix and are not a substitute for professional structural mix design.

## Testing

The initial manual functional testing covered 10 scenarios, including document upload, answer accuracy, semantic retrieval, hallucination prevention, chat history, calculator accuracy and performance.

Initial reported results: 10 out of 10 tests passed.

## Limitations

- Supports text-based PDFs; scanned documents require OCR.
- Retrieves a single relevant chunk per question.
- Requires a locally running Ollama model.
- Further testing with diverse documents is required.
- Not intended for production-critical engineering decisions.

## Future Enhancements

- Multiple-document analysis
- Source citations
- OCR for scanned documents
- Automated BOQ extraction
- Multilingual support
- Construction report generation
- Cloud deployment

## Developer

Ankadi Sai

Civil Engineering graduate exploring Generative AI application development and intelligent construction automation.