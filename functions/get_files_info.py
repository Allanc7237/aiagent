import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        data = ""
        current_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(current_directory, directory))
        valid_target = os.path.commonpath([current_directory, target_dir]) == current_directory
        if not valid_target:
            raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        if not os.path.isdir(target_dir):
            raise Exception(f'Error: "{directory}" is not a directory')
        for item in os.listdir(target_dir):
            file_path = os.path.join(target_dir,item)
            data += f"- {item}: "
            data += f"file_size={os.path.getsize(file_path)} bytes, "
            data += f"is_dir={os.path.isdir(file_path)}"
            data += "\n"
        return data
    except Exception as e:
        return f"Error: {e}"
    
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
    ),
)