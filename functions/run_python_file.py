import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run code in specified directory relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file, relative to the working directory ",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Arguments to be passed to the function"
                }
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_path =  os.path.abspath(working_directory)
        clean_file_path = os.path.normpath(os.path.join(abs_path, file_path))
        if os.path.commonpath([abs_path, clean_file_path]) != abs_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(clean_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", clean_file_path]
        if args:
            command.extend(args)
        procces_result = subprocess.run(
            command,cwd=abs_path,
            capture_output=True,
            timeout=30,
            text=True
        )
        report: list[str] =[]
        if procces_result.returncode != 0:
            report.append(f'Process exited with code {procces_result.returncode}')
        if not procces_result.stdout and not procces_result.stderr:
            report.append('No output produced')
        if procces_result.stdout:
            report.append(f'STDOUT:\n{procces_result.stdout}')
        if procces_result.stderr:
            report.append(f'STDERR:\n{procces_result.stderr}')
        return "\n".join(report)
    except Exception as e:
        return f'Error: executing Python file: {e}'
