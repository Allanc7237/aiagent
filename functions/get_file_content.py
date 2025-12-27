import os

def get_file_content(working_directory, file_path):
    try:
        content = ""
        current_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(current_directory, file_path))
        valid_target = os.path.commonpath([current_directory, target_dir]) == current_directory
        if not valid_target:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(target_dir):
            raise Exception(f'Error: File not found or is not a regular file: "{file_path}"')
        content = open(target_dir).read(10000)
        return content
    except Exception as e:
        return f"Error: {e}"