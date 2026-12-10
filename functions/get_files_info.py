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
        #return f'Success: "{directory}" is within the working directory'

        dir_contents: list[str] = os.listdir(target_dir)
        dir_info= target_directory_information(dir_contents, target_dir)
        return "\n".join(dir_info)




    except Exception as e:
        return f'Error: {e}'

def target_directory_information(contents: list, target_path):
    try:
        dir_info = []
        for file in contents:
            file_full_path = os.path.join(target_path, file)
            size = os.path.getsize(file_full_path)
            existing_directory = valid_directory(file_full_path)
            dir_info.append(f"- {file}: file_size={size} bytes, is_dir={existing_directory}")
        return dir_info
    except Exception as e:
        return f"Error: There was a problem with a file: {e}"

def valid_directory(target_path: str) -> bool:
    return os.path.isdir(target_path)
