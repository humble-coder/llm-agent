import os
from google.genai import types

MAX_CHARS = 10000

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(target_dir):
            raise Exception(f'Error: File not found or is not a regular file: "{file_path}"')
        with open(target_dir, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            print(file_content_string)
    except Exception as e:
        print(e)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Displays up to 10,000 characters of a file's content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path of the file to read from",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Name of the file to read from",
            ),
        },
        required=["working_directory", "file_path"],
    ),
)
