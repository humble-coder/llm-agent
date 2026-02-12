import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(target_dir):
            raise Exception(f'Error: Cannot write to "{file_path}" as it is a directory')
        os.makedirs(os.path.normpath(working_dir_abs), exist_ok=True)
        with open(target_dir, "w") as f:
            f.write(content)
            num_characters = len(content)
            print(f"{num_characters} characters written")
    except Exception as e:
        print(e)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the content passed as an argument to the specified directory and file path",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path of the file to be written to",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Name of the file to write to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file"
            ),
        },
        required=["working_directory", "file_path", "content"]
    ),
)
