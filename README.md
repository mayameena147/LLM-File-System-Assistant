# LLM File Assistant - Assignment Submission

## 📌 Overview

This project implements a File System Tooling Layer integrated with an
LLM capable of calling tools dynamically.

The system can:

-   Read resume files (PDF, TXT, DOCX)
-   List files with metadata
-   Search keywords inside files
-   Write content to files
-   Allow an LLM to decide which tool to call based on user queries

------------------------------------------------------------------------

## 🧠 Learning Objectives Covered

-   LLM function calling / tool usage
-   Structured tool interface implementation
-   File I/O handling in Python
-   Document parsing and validation
-   Error handling best practices

------------------------------------------------------------------------

# 📂 Project Structure

    project_root/
    │
    ├── fs_tools.py
    ├── llm_file_assistant.py
    ├── requirements.txt
    ├── README.md
    └── sample_resumes/

------------------------------------------------------------------------

# ⚙️ Setup Instructions

## 1️⃣ Create Virtual Environment

``` bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

## 2️⃣ Install Dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

# 📦 Dependencies

Typical requirements.txt:

    openai
    anthropic
    python-docx
    pypandoc
    reportlab
    PyPDF2

------------------------------------------------------------------------

# 🛠 Part A - File System Tools

### 1️⃣ read_file(filepath: str) → dict

Reads: - .pdf - .docx - .txt

Returns:

``` json
{
  "status": "success",
  "content": "...",
  "metadata": {
    "size": "10KB",
    "modified_time": "..."
  }
}
```

Handles: - File not found - Unsupported extension - Parsing errors

------------------------------------------------------------------------

### 2️⃣ list_files(directory: str, extension: str=None) → list

Returns: - File name - Size - Modified date

Example:

``` json
[
  {
    "name": "resume_john_doe.pdf",
    "size": "15KB",
    "modified": "2026-02-27"
  }
]
```

------------------------------------------------------------------------

### 3️⃣ write_file(filepath: str, content: str) → dict

-   Creates directories if missing
-   Writes content
-   Returns success/failure

------------------------------------------------------------------------

### 4️⃣ search_in_file(filepath: str, keyword: str) → dict

-   Case-insensitive search
-   Returns matching lines with surrounding context

Example:

``` json
{
  "matches": [
    "Experienced in Python and Django development..."
  ]
}
```

------------------------------------------------------------------------

# 🤖 Part B - LLM Integration

The LLM decides which tool to call.

Example user queries:

-   "Read all resumes in the resumes folder"
-   "Find resumes mentioning Python experience"
-   "Create a summary file for resume_john_doe.pdf"

The LLM: 1. Parses user intent 2. Calls appropriate tool 3. Returns
structured response

------------------------------------------------------------------------

# ▶️ Running the Assistant

``` bash
python llm_file_assistant.py
```

Example interaction:

    User: Find resumes mentioning Python
    Assistant: (calls list_files + search_in_file tools)


