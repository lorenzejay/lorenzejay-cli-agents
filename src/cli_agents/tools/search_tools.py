from crewai.tools import BaseTool
import os
import subprocess

class GrepTool(BaseTool):
    name: str = "Grep Search"
    description: str = "Search for a pattern in files within a directory. Useful for finding code snippets or usages."

    def _run(self, pattern: str, directory: str = ".") -> str:
        try:
            # Using git grep if available as it respects .gitignore, otherwise normal grep
            if os.path.exists(os.path.join(directory, ".git")):
                command = ["git", "grep", "-n", pattern]
            else:
                command = ["grep", "-r", "-n", pattern, directory]
            
            result = subprocess.run(
                command,
                cwd=directory,
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                return result.stdout
            elif result.returncode == 1:
                return "No matches found."
            else:
                return f"Error searching: {result.stderr}"
        except Exception as e:
            return f"Error executing grep: {str(e)}"
