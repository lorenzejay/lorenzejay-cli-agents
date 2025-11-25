import os
from pathlib import Path
from typing import List, Dict

class MemoryManager:
    def __init__(self, memory_dir: str = "~/.crewai_agent/memories"):
        self.memory_dir = Path(os.path.expanduser(memory_dir))
        self._ensure_memory_dir()

    def _ensure_memory_dir(self):
        """Ensure the memory directory exists."""
        if not self.memory_dir.exists():
            self.memory_dir.mkdir(parents=True, exist_ok=True)

    def list_memories(self) -> List[str]:
        """List all memory files."""
        return [f.name for f in self.memory_dir.glob("*.md")]

    def add_memory(self, name: str, content: str):
        """Add a new memory file."""
        if not name.endswith(".md"):
            name += ".md"
        
        file_path = self.memory_dir / name
        with open(file_path, "w") as f:
            f.write(content)

    def get_all_memories(self) -> str:
        """Read and concatenate all memories."""
        memories = []
        for memory_file in self.memory_dir.glob("*.md"):
            with open(memory_file, "r") as f:
                content = f.read()
                memories.append(f"--- Memory: {memory_file.name} ---\n{content}\n")
        
        if not memories:
            return "No memories found."
        
        return "\n".join(memories)

    def get_memory(self, name: str) -> str:
        """Get content of a specific memory."""
        if not name.endswith(".md"):
            name += ".md"
        
        file_path = self.memory_dir / name
        if file_path.exists():
            with open(file_path, "r") as f:
                return f.read()
        return ""
