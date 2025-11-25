from crewai.tools import BaseTool
import os

class FileWriteTool(BaseTool):
    name: str = "Write File"
    description: str = "Writes content to a file. Useful for creating or overwriting files with code."

    def _run(self, file_path: str, content: str) -> str:
        try:
            # Ensure directory exists
            directory = os.path.dirname(file_path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
            
            with open(file_path, "w") as f:
                f.write(content)
            return f"Successfully wrote to {file_path}"
        except Exception as e:
            return f"Error writing to file: {str(e)}"

class FileReadTool(BaseTool):
    name: str = "Read File"
    description: str = "Reads content from a file."

    def _run(self, file_path: str) -> str:
        try:
            if not os.path.exists(file_path):
                return f"Error: File {file_path} does not exist."
            
            with open(file_path, "r") as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {str(e)}"

class ListDirectoryTool(BaseTool):
    name: str = "List Directory"
    description: str = "Lists files and directories in a given path."

    def _run(self, directory: str = ".") -> str:
        try:
            if not os.path.exists(directory):
                return f"Error: Directory {directory} does not exist."
            
            items = os.listdir(directory)
            formatted_output = []
            for item in items:
                path = os.path.join(directory, item)
                if os.path.isdir(path):
                    formatted_output.append(f"[DIR]  {item}")
                else:
                    formatted_output.append(f"[FILE] {item}")
            
            return "\n".join(sorted(formatted_output))
        except Exception as e:
            return f"Error listing directory: {str(e)}"

