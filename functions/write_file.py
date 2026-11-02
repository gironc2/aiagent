import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write text to a specified file relative to the working directory, to write file including overwriting existing file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file to write, relative to the working directory (default is the working directory itself)",
                },
                "content": {
                    "type": "string",
                    "description": "Text content to write to the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if valid_target_file is False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
        # Will be True or False
        existing_dir = os.path.isdir(target_file)

        if existing_dir is True:
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        else:

            parent_dir = os.path.dirname(target_file)
            os.makedirs(parent_dir,exist_ok=True)

            with open(target_file, "w") as f:

                f.write(content)

            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"