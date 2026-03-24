import os

from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the content of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    import os

    working_directory_abs_path = os.path.abspath(working_directory)
    target_file_abs_path = os.path.normpath(os.path.join(working_directory_abs_path, file_path))

    valid_target_file = os.path.commonpath([working_directory_abs_path, target_file_abs_path]) == working_directory_abs_path

    if not valid_target_file:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file_abs_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    max_chars = 10000  # Limit the number of characters read to avoid overwhelming output
    try:
        with open(target_file_abs_path, 'r') as f:
            content = f.read(max_chars)
            if len(content) == max_chars:
                content += f'[...File "{file_path}" truncated at {max_chars} characters]'
            return content
    except Exception as e:
        return f'Error: Cannot read file "{file_path}": {str(e)}'

