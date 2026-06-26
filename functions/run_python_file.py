import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a specified python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to desired python file, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="String array of optional command line arguments to be passed to the python program",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Individual command line arguments to be passed to the python program"
                ),
            ),
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", abs_file_path]
        if args:
            command.extend(args)
        completed_process = subprocess.run(command,
                                           cwd=abs_working_dir,
                                           capture_output=True,
                                           text=True,
                                           timeout=30)
        
        output_string = ""
        if completed_process.returncode != 0:
            output_string += f"Process exited with code {completed_process.returncode}\n"
        if not completed_process.stdout and not completed_process.stderr:
            output_string += "No output produced\n"
        else:
            output_string += f"STDOUT: {completed_process.stdout}\n"
            output_string += f"STDERR: {completed_process.stderr}\n"
        return output_string

    except ValueError as err:
        return f"Error: ValueError - {err}"
    except FileNotFoundError as err:
        return f"Error: FileNotFoundError - {err}"
    except OSError as err:
        return f"Error: OSError - {err}"
    except Exception as err:
        return f"Error: There was an {type(err)} error - {err}"