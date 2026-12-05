import os
import subprocess
from subprocess import CompletedProcess
from openai.types.chat import ChatCompletionToolUnionParam


schema_run_python_file: ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified python file with a given file path relative to the working directory and a set of optional arguments adn returns its outputs",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The file path relative to the working directory to get the python file",
                },
                "args": {
                "type": "array",
                "items": {"type": "string"},
                "description": "Additional commands to specify the arguments that the python file might require"
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_path: str = os.path.join(working_dir_abs, file_path)
        target_path = os.path.normpath(target_path)

        # Check if the target file is from a valid path
        is_valid_target_path: bool = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not is_valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Check if the target file path points to a valid file
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        # Create commands to run subprocesses
        command: list[str] = ["python", target_path]
        if args is not None:
            command.extend(args)

        # Run the subprocesses and store the results in a variable
        comp_process: CompletedProcess[str] = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30
        )

        return_parts = []
        if comp_process.returncode != 0:
            return_parts.append(
                f"Process exited with code {comp_process.returncode}"
            )

        if comp_process.stdout == "" and comp_process.stderr == "":
            return_parts.append("No output produced")
        else:
            if comp_process.stdout:
                return_parts.append(f"STDOUT: {comp_process.stdout}")
            if comp_process.stderr:
                return_parts.append(f"STDERR: {comp_process.stderr}")

        return "\n".join(return_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"