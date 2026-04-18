import os

def get_files_info(working_directory, directory="."):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        valid_target_dir = os.path.commonpath([target_dir, abs_working_dir]) == abs_working_dir
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory\n'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory\n'
        
        path_content_metadata = ""
        for item in os.listdir(target_dir):
            name = item
            size = os.path.getsize(os.path.join(target_dir, name))
            is_dir = True if os.path.isdir(os.path.join(target_dir, name)) else False
            path_content_metadata += f"- {name}: file_size={size} bytes, is_dir={is_dir}\n"
        
        return path_content_metadata
    
    except ValueError as err:
        return f"Error: ValueError - {err}\n"
    except FileNotFoundError as err:
        return f"Error: FileNotFoundError{err}\n"
    except Exception as err:
        return f"Error: There was an {type(err)} error - {err}\n"