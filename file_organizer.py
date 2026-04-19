import os
import shutil
import fitz  # PyMuPDF

CATEGORIES = {
    "Invoices_and_Receipts": ["invoice", "receipt", "total", "amount due", "tax", "billing", "payment"],
    "Code_and_Development": ["def ", "class ", "import ", "struct", "void main", "function()", "const ", "let "],
    "Study_Materials": ["chapter", "lecture", "syllabus", "assignment", "university", "professor", "theory"],
    "Personal_Documents": ["diary", "journal", "confidential", "passport", "identity"]
}

def extract_text(file_path):
    """Attempt to extract text from a given file to determine its content."""
    text = ""
    try:
        # Handle PDF files
        if file_path.lower().endswith(".pdf"):
            with fitz.open(file_path) as doc:
                for page in doc:
                    text += page.get_text()
                    
        # Handle simple Text files
        elif file_path.lower().endswith((".txt", ".md", ".csv", ".json", ".py", ".html", ".js")):
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()
                
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        
    return text.lower()

def determine_category(text, file_ext):
    """Determine the semantic category of the file based on keywords."""
    if not text.strip():
        # Fallback to extension based sorting if no text could be extracted
        if file_ext in [".png", ".jpg", ".jpeg", ".mp4", ".gif"]:
            return "Media"
        elif file_ext in [".zip", ".rar", ".7z", ".tar", ".gz"]:
            return "Archives"
        elif file_ext in [".exe", ".msi", ".apk", ".dmg"]:
            return "Executables"
        return "Uncategorized"

    # Score each category based on keyword occurrences
    scores = {category: 0 for category in CATEGORIES}
    
    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in text:
                scores[category] += text.count(keyword)
                
    # Find the category with highest score
    best_category = max(scores, key=scores.get)
    if scores[best_category] > 0:
        return best_category
        
    return "Uncategorized_Documents"

def organize_folder(folder_path):
    """Iterates through a folder, determines categories, and moves files."""
    if not os.path.exists(folder_path):
        return {"error": "Folder does not exist."}
        
    logs = []
    
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        
        # Skip directories
        if os.path.isdir(file_path):
            continue
            
        _, ext = os.path.splitext(filename)
        ext = ext.lower()
        
        text = extract_text(file_path)
        category = determine_category(text, ext)
        
        category_path = os.path.join(folder_path, category)
        os.makedirs(category_path, exist_ok=True)
        
        # Move file
        target_path = os.path.join(category_path, filename)
        
        # Avoid overwriting files with the same name
        if os.path.exists(target_path):
            base, extension = os.path.splitext(filename)
            target_path = os.path.join(category_path, f"{base}_copy{extension}")
            
        shutil.move(file_path, target_path)
        logs.append({"file": filename, "category": category})
        
    return {"success": True, "logs": logs}
