from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    import os

    if directory == ".":
        directory_text = 'current'
    else:
        directory_text = f"'{directory}'"

    working_directory_abs_path = os.path.abspath(working_directory)
    target_directory_abs_path = os.path.normpath(os.path.join(working_directory_abs_path, directory))

    valid_target_dir = os.path.commonpath([working_directory_abs_path, target_directory_abs_path]) == working_directory_abs_path

    response_lines = [f'Result for {directory_text} directory:'] 

    if not valid_target_dir:
        response_lines.append(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        print("\n".join(response_lines))
        return
    
    if not os.path.isdir(target_directory_abs_path):
        response_lines.append(f'Error: "{directory}" is not a directory')
        print("\n".join(response_lines))
        return

    for item in os.listdir(target_directory_abs_path):
        try:
            item_name = os.path.basename(item)
            item_size = os.path.getsize(os.path.join(target_directory_abs_path, item))
            is_dir = os.path.isdir(os.path.join(target_directory_abs_path, item))
            response_lines.append(f'- {item_name}: file_size={item_size} bytes, is_dir={is_dir}')
        except Exception as e:
            response_lines.append(f'- {item_name}: Error retrieving info ({str(e)})')
        
    #print("\n".join(response_lines))
    return "\n".join(response_lines)
