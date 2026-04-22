import os

from config import MAX_CHARS_LIMIT

def get_file_content(working_directory, file_path):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory\n'
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"\n'
        
        content = ""
        with open(abs_file_path, "r") as file:
            content = file.read(MAX_CHARS_LIMIT)
            if file.read(1):
                content += f'\n[...File "{file_path}" truncated at {MAX_CHARS_LIMIT} characters]'
        
        return content
    
    except ValueError as err:
        return f"Error: ValueError - {err}\n"
    except FileNotFoundError as err:
        return f"Error: FileNotFoundError - {err}\n"
    except OSError as err:
        return f"Error: OSError - {err}\n"
    except Exception as err:
        return f"Error: There was an {type(err)} error - {err}\n"