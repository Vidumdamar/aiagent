import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path: str = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        dir_contents: list[str] = sorted(os.listdir(target_dir))
        dir_info = target_directory_information(dir_contents, target_dir)
        return "\n".join(dir_info)
    except Exception as e:
        return f'Error: {e}'

def target_directory_information(contents: list[str], target_path: str) -> list[str]:
    dir_info = []
    for name in contents:
        file_full_path = os.path.join(target_path, name)
        size = os.path.getsize(file_full_path)
        existing_directory = os.path.isdir(file_full_path)
        dir_info.append(f"- {name}: file_size={size} bytes, is_dir={existing_directory}")
    return dir_info
