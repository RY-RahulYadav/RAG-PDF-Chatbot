# PDF Question Chatbot

A Streamlit application that allows users to upload a PDF document and ask questions about its content. The application leverages Google's Generative AI to provide accurate answers based on the document's content.

## Features

- PDF document upload
- Natural language question answering
- Context-aware responses using Google's Gemini 2.5 Flash model
- Vector-based document retrieval with FAISS
- User-friendly Streamlit interface

## Architecture

This application uses:
- **LangChain**: Framework for developing applications powered by language models
- **Google Generative AI (Gemini)**: For text generation and embeddings
- **FAISS**: For efficient similarity search and vector storage
- **Streamlit**: For the web interface

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Google AI API key

### Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/RY-RahulYadav/NLP-Project.git
   cd NLP-Project
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the root directory with your Google AI API key:
   ```
   GOOGLE_API_KEY=your_google_api_key_here
   ```

### Usage

1. Run the application:
   ```bash
   streamlit run app.py
   ```

2. Open your web browser and navigate to the address shown in the terminal (typically http://localhost:8501)

3. Upload a PDF document using the file uploader

4. Ask questions about the document in the text input field

## How It Works

1. When a PDF is uploaded, it's loaded and processed using `PyPDFLoader`
2. The document content is embedded using Google's embedding model
3. Embeddings are stored in a FAISS vector database for efficient retrieval
4. When a user asks a question, the system:
   - Converts the question to an embedding
   - Retrieves the most relevant document sections using FAISS
   - Sends the question and relevant context to Google's Gemini model
   - Returns the model's answer to the user

## Requirements

```
streamlit
langchain
langchain-community
langchain-google-genai
faiss-cpu
PyPDF2
python-dotenv
pypdf
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- This project uses [LangChain](https://github.com/langchain-ai/langchain) for LLM integration
- [Streamlit](https://streamlit.io/) for the web interface
- [Google Generative AI](https://ai.google.dev/) for natural language processing
