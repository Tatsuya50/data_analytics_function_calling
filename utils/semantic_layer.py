import json
import yaml
import os

# Define path to the catalog YAML file
CATALOG_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'catalog.yaml')

def load_data_catalog():
    """
    Loads the data catalog from the YAML file.
    """
    if not os.path.exists(CATALOG_PATH):
        return {}
    
    with open(CATALOG_PATH, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def get_data_catalog():
    """
    Retrieves the data catalog which describes available data sources, 
    their contents, and how to access them.
    
    Returns:
        str: A JSON string representation of the data catalog.
    """
    catalog = load_data_catalog()
    return json.dumps(catalog, indent=2, ensure_ascii=False)

# Tool schema definition for the semantic layer
semantic_layer_tool = {
    "type": "function",
    "function": {
        "name": "get_data_catalog",
        "description": "ALWAYS call this tool FIRST to understand what data is available. Returns a catalog of data sources with descriptions and filenames.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
}
