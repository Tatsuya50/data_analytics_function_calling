import json

# Define the semantic layer (Data Catalog)
# This maps logical data concepts to physical files and descriptions.
DATA_CATALOG = {
    "employees": {
        "title": "Employee Data",
        "description": "List of company employees, including their IDs, names, roles, and departments.",
        "filename": "employees.csv",
        "file_type": "csv",
        "usage_guide": "Use read_data_file with filename='employees.csv'. Good for questions about staff, roles, or team structure."
    },
    "project_info": {
        "title": "Project Documentation",
        "description": "Overview of the current project, including the programming language, frameworks, and tools being used.",
        "filename": "sample.txt",
        "file_type": "txt",
        "usage_guide": "Use read_data_file with filename='sample.txt'. Good for questions about technical specs or project background."
    },
    "sales_data": {
        "title": "Sales Data 2024",
        "description": "Sales transaction records for the year 2024, including date, product, amount, sales representative, and region.",
        "filename": "sales.csv",
        "file_type": "csv",
        "usage_guide": "Use read_data_file with filename='sales.csv'. Contains detailed transaction data. Join with employees data on 'sales_rep' = 'name' if needed."
    }
}

def get_data_catalog():
    """
    Retrieves the data catalog which describes available data sources, 
    their contents, and how to access them.
    
    Returns:
        str: A JSON string representation of the data catalog.
    """
    return json.dumps(DATA_CATALOG, indent=2, ensure_ascii=False)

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
