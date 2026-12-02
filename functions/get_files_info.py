import os

FileData = tuple[int, bool]

def get_files_info(working_directory: str, directory: str = ".") -> str | dict[str, dict[str, FileData]]:
    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_dir: str = os.path.normpath(os.path.join(working_dir_abs, directory))

        # Check if the directory is valid
        is_valid_target_dir: bool = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not is_valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Check if the target directory is a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        # Creation of the return structure
        dir_data: dict[str, dict[str, FileData]] = {}
        # List of names that contains the target directory
        files_list: list[str] = os.listdir(target_dir)

        # Only for print purposes
        current_dir: str = directory
        if directory == ".":
            current_dir = "current"

        # Initialize the dictionary for the directory
        dir_data[current_dir] = {}

        for file in files_list:
            file_path: str = os.path.join(target_dir, file)
            size: int = os.path.getsize(file_path)
            is_dir: bool = os.path.isdir(file_path)

            dir_data[current_dir][file] = (size, is_dir)

        return dir_data
    
    except Exception as e:
        return f"Error: {e}"