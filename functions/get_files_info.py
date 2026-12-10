import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path: str = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not valid_directory(target_dir):
            return f'Error: "{directory}" is not a directory'
        return f'Success: "{directory}" is within the working directory'

    except Exception as e:
        return f'Error: {e}'



def valid_directory(target_path: str) -> bool:
    return os.path.isdir(target_path)
