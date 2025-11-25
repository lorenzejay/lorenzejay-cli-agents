from crewai.tools import BaseTool
import os

class TodoPlanningTool(BaseTool):
    name: str = "Manage Todo List"
    description: str = "Read, append, or complete tasks in the TODO list. Action can be 'read', 'append', 'complete', or 'update'. Content is required for 'append' and 'complete'."

    def _run(self, action: str, content: str = "") -> str:
        todo_dir = os.path.join(os.getcwd(), "temp")
        os.makedirs(todo_dir, exist_ok=True)
        todo_file = os.path.join(todo_dir, "TODO.md")
        
        try:
            if action == "read":
                if not os.path.exists(todo_file):
                    return "TODO list is empty."
                with open(todo_file, "r") as f:
                    return f.read()
            
            elif action == "append":
                with open(todo_file, "a") as f:
                    f.write(f"\n- [ ] {content}")
                return f"Added task: {content}"
            
            elif action == "complete":
                if not os.path.exists(todo_file):
                    return "TODO list is empty."
                
                with open(todo_file, "r") as f:
                    lines = f.readlines()
                
                updated_lines = []
                found = False
                for line in lines:
                    if content in line and "- [ ]" in line:
                        # Mark as done with [x] and strikethrough
                        # Preserve indentation if any
                        prefix, rest = line.split("- [ ]", 1)
                        stripped_rest = rest.strip()
                        updated_lines.append(f"{prefix}- [x] ~~{stripped_rest}~~\n")
                        found = True
                    else:
                        updated_lines.append(line)
                
                if found:
                    with open(todo_file, "w") as f:
                        f.writelines(updated_lines)
                    return f"Marked task as completed: {content}"
                else:
                    return f"Task not found or already completed: {content}"

            elif action == "update":
                 with open(todo_file, "w") as f:
                     f.write(content)
                 return "Updated TODO list."

            else:
                return "Invalid action. Use 'read', 'append', 'complete', or 'update'."
        except Exception as e:
            return f"Error managing TODO list: {str(e)}"
