import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_path_wd = os.path.abspath(working_directory)
        clean_file_path = os.path.normpath(os.path.join(abs_path_wd, file_path))

        if os.path.commonpath([clean_file_path, abs_path_wd]) != abs_path_wd:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(clean_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(clean_file_path, 'r') as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += (
                f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
            return file_content_string
    except Exception as e:
        return f'Error: {e}'
