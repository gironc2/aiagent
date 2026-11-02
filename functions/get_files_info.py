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
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if valid_target_dir is False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
        valid_dir = os.path.isdir(target_dir)

        if valid_dir is False:
            return f'Error: "{directory}" is not a directory'

        else:
            #return f'Success: "{directory}" is within the working directory'
            file_info = []
            list_of_dir = os.listdir(target_dir)

            
            for contents in list_of_dir:

                contents_abs = os.path.normpath(os.path.join(target_dir, contents))

                contents_name = contents
                contents_size = os.path.getsize(contents_abs)
                is_dir = os.path.isdir(contents_abs)
                current_info = (f"- {contents_name}: file_size={contents_size}, is_dir={is_dir}")
                file_info.append(current_info) 

            
            return('\n'.join(file_info))

                
    
    except Exception as e:
        return f"Error: {e}"
