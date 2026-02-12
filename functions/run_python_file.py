import os, subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            raise Exception(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(target_dir):
            raise Exception(f'Error: "{file_path}" does not exist or is not a regular file')
        if not target_dir.endswith(".py"):
            raise Exception(f'Error: "{file_path}" is not a Python file')

        command = ["python", target_dir]
        if args:
            command.extend(args)
        process_result = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output_string = ""
        if process_result.returncode != 0:
            output_string += f"Process exited with code {process_result.returncode}\n"
        if not (process_result.stdout or process_result.stderr):
            output_string += "No output produced\n"
        else:
            if process_result.stdout:
                output_string += f"STDOUT: {process_result.stdout}\n"
            if process_result.stderr:
                output_string += f"STDERR: {process_result.stderr}\n"
        print(output_string)
        return output_string
    except Exception as e:
        print(e)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the python file specified by the directory, file, and arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path of the python file to be run",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Name of python file to be run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="The arguments to pass to the python file"
            ),
        },
        required=["working_directory", "file_path", "args"]
    ),
)
