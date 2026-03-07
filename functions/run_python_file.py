import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if valid_target_dir == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_file) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_file.endswith(".py") == False:
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args != None:
            command.extend(args)
        completed_process = subprocess.run(command, capture_output=True ,cwd=working_dir_abs,timeout=30,text=True)
        if completed_process.returncode != 0:
            output_str = "Process exited with code x"
        elif completed_process.stdout == None and completed_process.stderr==None:
            output_str = "No output produced"
        else:
            if completed_process.stdout != "":     
                output_str = "STDOUT: " + completed_process.stdout
            if completed_process.stderr != "":     
                output_str = "STDERR: " + completed_process.stderr
        return output_str


    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs a called python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to a python file to run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of additional arguments to pass to the Python script when executing it",
            ),
        },
        required = ["file_path"]
    ),
)
        