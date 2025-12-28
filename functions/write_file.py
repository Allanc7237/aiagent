import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        current_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(current_directory, file_path))
        valid_target = os.path.commonpath([current_directory, target_dir]) == current_directory
        if not valid_target:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(target_dir):
            raise Exception(f'Error: Cannot write to "{file_path}" as it is a directory')
        os.makedirs(working_directory,exist_ok=True)
        file = open(target_dir,"w")
        file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file new content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path of file to write to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the designated file",
            ),
        },
        required=["file_path"],
    ),
)