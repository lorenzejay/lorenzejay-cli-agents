from crewai.tools import BaseTool
import os
import yaml

class SkillDiscoveryTool(BaseTool):
    name: str = "Discover Skills"
    description: str = "List available skills from the .skills directory. Returns the name and description of each skill."

    def _run(self) -> str:
        skills_dirs = [
            os.path.join(os.getcwd(), ".skills"),
            os.path.expanduser("~/.crewai_agent/skills")
        ]
        
        found_skills = []
        
        for skills_dir in skills_dirs:
            if not os.path.exists(skills_dir):
                continue
                
            for item in os.listdir(skills_dir):
                skill_path = os.path.join(skills_dir, item)
                if os.path.isdir(skill_path):
                    skill_md = os.path.join(skill_path, "SKILL.md")
                    if os.path.exists(skill_md):
                        try:
                            # Parse the frontmatter manually or just read the first few lines
                            # For simplicity, let's assume standard format and just read the file to find description
                            with open(skill_md, "r") as f:
                                content = f.read()
                                # Simple parsing for now, looking for "description:" in frontmatter
                                # A more robust solution would use python-frontmatter but let's keep dependencies low
                                lines = content.split('\n')
                                description = "No description found."
                                for line in lines:
                                    if line.strip().startswith("description:"):
                                        description = line.split(":", 1)[1].strip()
                                        break
                                found_skills.append(f"- {item}: {description}")
                        except Exception as e:
                            found_skills.append(f"- {item}: Error reading skill ({str(e)})")
        
        if not found_skills:
            return "No skills found in .skills/ or ~/.crewai_agent/skills/."
        
        return "Available Skills:\n" + "\n".join(found_skills)

class SkillLoaderTool(BaseTool):
    name: str = "Load Skill"
    description: str = "Load the instructions for a specific skill. Provide the skill name."

    def _run(self, skill_name: str) -> str:
        skills_dirs = [
            os.path.join(os.getcwd(), ".skills"),
            os.path.expanduser("~/.crewai_agent/skills")
        ]
        
        for skills_dir in skills_dirs:
            skill_path = os.path.join(skills_dir, skill_name, "SKILL.md")
            if os.path.exists(skill_path):
                try:
                    with open(skill_path, "r") as f:
                        return f"Instructions for {skill_name}:\n\n{f.read()}"
                except Exception as e:
                    return f"Error loading skill {skill_name}: {str(e)}"
        
        return f"Skill '{skill_name}' not found."
