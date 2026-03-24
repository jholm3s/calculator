from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of string arguments to pass to the Python file when executing",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    import os
    import subprocess
    import sys

    working_directory_abs_path = os.path.abspath(working_directory)
    target_file_abs_path = os.path.normpath(os.path.join(working_directory_abs_path, file_path))

    valid_target_file = os.path.commonpath([working_directory_abs_path, target_file_abs_path]) == working_directory_abs_path

    if not valid_target_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file_abs_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", target_file_abs_path]
    if args:
        command.extend(args)
    
    output = ""
    try:
        result = subprocess.run(command, capture_output=True, text=True, cwd=working_directory_abs_path, timeout=30)
        if result.returncode != 0:
            output += f'Error: Process exited with code {result.returncode}\n'
        elif result.stdout == None or result.stderr == None:
            output += f'No output produced\n'
        else:
            output += f'STDOUT: {result.stdout}\nSTDERR: {result.stderr}\n'
    except Exception as e:
        output += f'Error: executing Python file: {e}'
    return output