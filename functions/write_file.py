import os

def write_file(working_directory, file_path, content):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot write to  "{file_path}" as it is outside the permitted working directory\n'
        if os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory\n'
        
        file_dirs_part = os.path.dirname(abs_file_path)
        os.makedirs(file_dirs_part, exist_ok=True)
        with open(abs_file_path, "w") as file:
            if file.writable:
                chars_written = file.write(content)
                if chars_written > 0:
                    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
                return f'Error: Content was not written to "{file_path}"\n'
        return f'Error: "{file_path}" was not opened sucessfully\n'
        
    except ValueError as err:
        return f"Error: ValueError - {err}\n"
    except FileNotFoundError as err:
        return f"Error: FileNotFoundError - {err}\n"
    except OSError as err:
        return f"Error: OSError - {err}\n"
    except Exception as err:
        return f"Error: There was an {type(err)} error - {err}\n"