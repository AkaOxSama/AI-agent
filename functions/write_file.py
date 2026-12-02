import os
from openai.types.chat import ChatCompletionToolUnionParam

schema_write_file: ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write or overwrite a file with a given content and a given file path relative to the working directory, it creates the file and parent directories if needed",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The file path relative to the working directory used to write the file"
                },
                "content": {
                    "type": "string",
                    "description": "The content that will be used to write in the file"
                },
            },
            "required": ["file_path", "content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_path: str = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        # Check if the target file is from a valid path
        is_valid_target_path: bool = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not is_valid_target_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        # Check if the target file is a directory
        if os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # Create all parent directories if missing
        os.makedirs(os.path.dirname(target_path) or ".", exist_ok=True)

        # Write in the file, changing its content
        with open(target_path, "w") as file:
            file.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


    except Exception as e:
        return f"Error: {e}"