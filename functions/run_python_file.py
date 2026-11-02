import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs python file in a specified file relative to the working directory, executing its commmands",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to run python file from, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type":"string",
                    }
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if valid_target_file is False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
        # Will be True or False
        is_regular_file = os.path.isfile(target_file)

        if is_regular_file is False:
            return f'Error: "{file_path}" does not exist or is not a regular file'

        ends_with_py = target_file.endswith(".py")

        if ends_with_py is False:
            return f'Error: "{file_path}" is not a Python file'

        else:
            command = ["python", target_file]

            if args is not None:
                command.extend(args)

            result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)

            output_parts = []

            if result.returncode != 0:
                output_parts.append(f"Process exited with code {result.returncode}")

            is_stdout_empty = len(result.stdout)==0
            is_stderr_empty = len(result.stderr)==0
            
            
            if is_stdout_empty and is_stderr_empty:
                output_parts.append(f"No output produced")
            
            if is_stdout_empty is False:
                output_parts.append(f'STDOUT: {result.stdout}')

            if is_stderr_empty is False:
                output_parts.append(f'STDERR: {result.stderr}')
                
            return "\n".join(output_parts)


    except Exception as e:
        return f"Error: {e}"