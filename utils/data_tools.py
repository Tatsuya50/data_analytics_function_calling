import os
import pypdf
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')

def list_data_files():
    """
    Lists all files in the data directory.
    
    Returns:
        list: A list of filenames in the data directory.
    """
    if not os.path.exists(DATA_DIR):
        return []
    return [f for f in os.listdir(DATA_DIR) if os.path.isfile(os.path.join(DATA_DIR, f))]

def read_data_file(filename):
    """
    Reads the content of a file from the data directory.
    Supports .txt, .csv, .json, and .pdf files.
    
    Args:
        filename (str): The name of the file to read.
        
    Returns:
        str: The content of the file as updated string.
    """
    filepath = os.path.join(DATA_DIR, filename)
    
    if not os.path.exists(filepath):
        return f"Error: File '{filename}' not found."
    
    ext = os.path.splitext(filename)[1].lower()
    
    try:
        if ext == '.pdf':
            text = ""
            try:
                reader = pypdf.PdfReader(filepath)
                for page in reader.pages:
                    text += page.extract_text() + "\n"
                return text.strip()
            except Exception as e:
                return f"Error reading PDF: {str(e)}"
        
        elif ext == '.csv':
            try:
                df = pd.read_csv(filepath)
                return df.to_markdown(index=False)
            except Exception as e:
                return f"Error reading CSV: {str(e)}"
        
        elif ext in ['.json', '.txt', '.md']:
            with open(filepath, 'r', encoding='utf-8') as f:
                return f.read()
        
        else:
            # Try reading as text for other extensions
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    return f.read()
            except:
                return f"Error: Unsupported file type '{ext}' and could not read as text."
                
    except Exception as e:
        return f"Error reading file: {str(e)}"

# Function definitions for Azure OpenAI tool use
tools_schema = [
    {
        "type": "function",
        "function": {
            "name": "list_data_files",
            "description": "Lists available files in the data directory that can be analyzed.",
            "parameters": {
                "type": "object",
                "properties": {},
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_data_file",
            "description": "Reads and returns the content of a specific file for analysis. Supports text, CSV (converted to markdown), and PDF.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "The exact name of the file to read (must be one returned by list_data_files)."
                    }
                },
                "required": ["filename"]
            }
        }
    }
]

available_functions = {
    "list_data_files": list_data_files,
    "read_data_file": read_data_file
}
