import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to a file at a specified file location relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to a file"
            )
        },
        required=["file_path", "content"]
    ),
)

def write_file(working_directory, file_path, content):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot write to  "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        file_dirs_part = os.path.dirname(abs_file_path)
        os.makedirs(file_dirs_part, exist_ok=True)
        with open(abs_file_path, "w") as file:
            if file.writable:
                chars_written = file.write(content)
                if chars_written > 0:
                    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
                return f'Error: Content was not written to "{file_path}"'
        return f'Error: "{file_path}" was not opened sucessfully'
        
    except ValueError as err:
        return f"Error: ValueError - {err}"
    except FileNotFoundError as err:
        return f"Error: FileNotFoundError - {err}"
    except OSError as err:
        return f"Error: OSError - {err}"
    except Exception as err:
        return f"Error: There was an {type(err)} error - {err}"