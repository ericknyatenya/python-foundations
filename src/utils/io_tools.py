"""
Utilities for input/output operations.
"""


def read_file(filepath):
    """
    Read the contents of a file.
    
    Args:
        filepath (str): Path to the file to read.
    
    Returns:
        str: Contents of the file.
    """
    try:
        with open(filepath, 'r') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None


def write_file(filepath, content, mode='w'):
    """
    Write content to a file.
    
    Args:
        filepath (str): Path to the file to write.
        content (str): Content to write.
        mode (str): File mode ('w' for write, 'a' for append).
    
    Returns:
        bool: True if successful, False otherwise.
    """
    try:
        with open(filepath, mode) as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"Error writing to file: {e}")
        return False


def read_lines(filepath):
    """
    Read lines from a file.
    
    Args:
        filepath (str): Path to the file to read.
    
    Returns:
        list: List of lines from the file.
    """
    try:
        with open(filepath, 'r') as f:
            return f.readlines()
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        return []
    except Exception as e:
        print(f"Error reading file: {e}")
        return []
