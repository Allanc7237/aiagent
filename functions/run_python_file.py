import os
import subprocess
from google.genai import types

def run_python_file(working_directory,file_path,args=None):
    try:
        result = ""
        current_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(current_directory, file_path))
        valid_target = os.path.commonpath([current_directory, target_dir]) == current_directory
        if not valid_target:
            raise Exception(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(target_dir):
            raise Exception(f'Error: "{file_path}" does not exist or is not a regular file')
        if not target_dir.endswith("py"):
            raise Exception(f'Error: "{file_path}" is not a Python file')
        
        command = ["python", target_dir]
        if not args is None:
            command.extend(args)
        complete_command = subprocess.run(command,text=True,capture_output=True,timeout=30)

        if not complete_command.returncode == 0:
            result += f"Process exited with code {complete_command.returncode}\n"

        if complete_command.stdout is None:
            result += "No output produced in STDOUT \n"
        else:
            result += f"STDOUT: {complete_command.stdout}\n"

        if complete_command.stderr is None:
            result += "No output produced in STDERR \n"
        else:
            result += f"STDERR: {complete_command.stderr}\n"
        return result
    
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs the specified python script",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Location of the python script to be ran",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="List of arguments to be passed in the script",
            ),
        },
        required=["file_path"],
    ),
)