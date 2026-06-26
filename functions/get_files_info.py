import os

# First schema example provided by boot.dev
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["directory"]
    ),
)

def get_files_info(working_directory, directory="."):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        valid_target_dir = os.path.commonpath([target_dir, abs_working_dir]) == abs_working_dir
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        path_content_metadata = ""
        for item in os.listdir(target_dir):
            name = item
            size = os.path.getsize(os.path.join(target_dir, name))
            is_dir = True if os.path.isdir(os.path.join(target_dir, name)) else False
            path_content_metadata += f"- {name}: file_size={size} bytes, is_dir={is_dir}\n"
        
        return path_content_metadata
    
    except ValueError as err:
        return f"Error: ValueError - {err}"
    except FileNotFoundError as err:
        return f"Error: FileNotFoundError{err}"
    except Exception as err:
        return f"Error: There was an {type(err)} error - {err}"