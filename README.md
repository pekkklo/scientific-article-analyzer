# Scientific Article Analyzer

A local Python application for analyzing scientific articles in PDF format using semantic search and a locally running language model.

## Features

- Extracts text from PDF documents.
- Splits extracted text into overlapping chunks.
- Generates text embeddings using BGE-M3.
- Finds relevant passages using cosine similarity.
- Generates answers to research questions using a local LLM.
- Displays answers and source page numbers through a Gradio interface.
- Supports multiple PDF documents and research questions.

## Architecture

```text
PDF documents
     |
     v
Text extraction (PyMuPDF)
     |
     v
Text chunking
     |
     v
Embeddings (BGE-M3)
     |
     v
Semantic search (cosine similarity)
     |
     v
LLM (Ollama)
     |
     v
Answers with source pages
```

## Technologies

- Python
- PyMuPDF
- Gradio
- NumPy
- Ollama
- BGE-M3 embeddings
- T-lite-it-2.1 GGUF language model

## Requirements

- Python
- Ollama
- Sufficient local hardware resources to run the selected models

## Installation

Clone the repository:

```bash
git clone https://github.com/pekkklo/scientific-article-analyzer.git
cd scientific-article-analyzer
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the models using Ollama:

```bash
ollama pull hf.co/t-tech/T-lite-it-2.1-GGUF:Q4_K_M
ollama pull hf.co/ggml-org/bge-m3-Q8_0-GGUF:Q8_0
```

## Usage

Start the application:

```bash
python main.py 400 30
```

The two arguments define:

- `400` — chunk size in words.
- `30` — overlap between consecutive chunks in words.

Open the local Gradio interface at:

```text
http://127.0.0.1:7860
```

Upload PDF documents, enter research questions (one per line), and start the analysis.

## Project Structure

```text
scientific-article-analyzer/
├── main.py
├── interface.py
├── pdf_parser.py
├── chunking.py
├── search_chunks.py
├── embeddings.py
├── llm.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Notes

- All language model inference and embedding generation are performed locally through Ollama.
- No paid external API is required.
- Semantic search uses NumPy and cosine similarity; no vector database is required.
- Generated answers are based on retrieved passages from the uploaded documents.

## License

This project is intended for educational and portfolio purposes.