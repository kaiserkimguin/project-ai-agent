import os
import subprocess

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
        