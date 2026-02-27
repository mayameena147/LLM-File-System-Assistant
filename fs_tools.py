"""
fs_tools.py

File System Tools for Resume Processing
Supports: PDF, TXT, DOCX
"""

import os
from pathlib import Path
from typing import Dict, List
from datetime import datetime

import PyPDF2
from docx import Document


# =========================
# 1️⃣ READ FILE
# =========================
def read_file(filepath: str) -> Dict:
    """
    Read resume file (PDF, TXT, DOCX)
    Returns structured response with metadata
    """
    try:
        path = Path(filepath)

        if not path.exists():
            return {"success": False, "error": "File not found"}

        file_extension = path.suffix.lower()

        if file_extension == ".pdf":
            content = _read_pdf(path)
        elif file_extension == ".txt":
            content = _read_txt(path)
        elif file_extension == ".docx":
            content = _read_docx(path)
        else:
            return {"success": False, "error": "Unsupported file type"}

        return {
            "success": True,
            "metadata": {
                "file_name": path.name,
                "file_size_kb": round(path.stat().st_size / 1024, 2),
                "modified_time": datetime.fromtimestamp(
                    path.stat().st_mtime
                ).isoformat(),
                "file_type": file_extension,
            },
            "content": content.strip(),
        }

    except Exception as e:
        return {"success": False, "error": str(e)}


def _read_pdf(path: Path) -> str:
    text = []
    with open(path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text.append(page_text)
    return "\n".join(text)


def _read_txt(path: Path) -> str:
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def _read_docx(path: Path) -> str:
    doc = Document(path)
    return "\n".join([para.text for para in doc.paragraphs])


# =========================
# 2️⃣ LIST FILES
# =========================
def list_files(directory: str, extension: str = None) -> List[Dict]:
    """
    List files in directory.
    Optional filter by extension.
    Returns file metadata.
    """
    try:
        path = Path(directory)

        if not path.exists() or not path.is_dir():
            return []

        files_data = []

        for file in path.iterdir():
            if file.is_file():
                if extension and file.suffix.lower() != extension.lower():
                    continue

                files_data.append(
                    {
                        "file_name": file.name,
                        "file_size_kb": round(file.stat().st_size / 1024, 2),
                        "modified_time": datetime.fromtimestamp(
                            file.stat().st_mtime
                        ).isoformat(),
                    }
                )

        return files_data

    except Exception:
        return []


# =========================
# 3️⃣ WRITE FILE
# =========================
def write_file(filepath: str, content: str) -> Dict:
    """
    Write content to file.
    Creates directory if needed.
    """
    try:
        path = Path(filepath)

        # Create directory if it doesn't exist
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8") as file:
            file.write(content)

        return {"success": True, "message": "File written successfully"}

    except Exception as e:
        return {"success": False, "error": str(e)}


# =========================
# 4️⃣ SEARCH IN FILE
# =========================
def search_in_file(filepath: str, keyword: str) -> Dict:
    """
    Case-insensitive search in file.
    Returns matches with surrounding context.
    """
    try:
        result = read_file(filepath)

        if not result.get("success"):
            return result

        content = result["content"]
        keyword_lower = keyword.lower()
        content_lower = content.lower()

        matches = []
        start = 0

        while True:
            index = content_lower.find(keyword_lower, start)
            if index == -1:
                break

            context_start = max(index - 30, 0)
            context_end = min(index + len(keyword) + 30, len(content))

            matches.append(content[context_start:context_end])

            start = index + len(keyword)

        return {
            "success": True,
            "keyword": keyword,
            "total_matches": len(matches),
            "matches": matches,
        }

    except Exception as e:
        return {"success": False, "error": str(e)}