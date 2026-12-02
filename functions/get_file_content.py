import os

from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_path: str = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Check if the target file is from a valid path
        is_valid_target_path: bool = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not is_valid_target_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if the target file is a file
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read the contents of the file and assing them to a variable
        with open(target_path, "r") as file:
            content: str = file.read(MAX_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content


    except Exception as e:
        return f"Error: {e}"


    