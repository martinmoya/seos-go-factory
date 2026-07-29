"""
SEOS Go Factory Plugin.
Generates Go (Golang) code and writes it to disk.
"""
import re
from pathlib import Path
from agents.base_agent import BaseAgent

class GoFactoryAgent(BaseAgent):
    description = "Go Factory (Golang). Usage: /go <description>"

    def execute(self, argument: str) -> str:
        if not argument.strip():
            return "Usage: /go <description>"

        prompt = (
            f"Generate modern Go code. Requirement: {argument}. "
            "Include package declaration, necessary imports, error handling, and comments. "
            "Return ONLY the raw code inside a markdown block."
        )
        response = self.context.llm.generate(prompt)

        project = self.context.project
        if project and "```" in response:
            code_parts = response.split("```")
            if len(code_parts) >= 3:
                code_block = code_parts[1]
                if "\n" in code_block:
                    first_line = code_block.split("\n", 1)[0].strip()
                    if first_line in ["go", "golang"]:
                        code = code_block.split("\n", 1)[1]
                    else:
                        code = code_block
                else:
                    code = code_block
                
                # Extraer nombre de funcion o struct
                match = re.search(r"func\s+(?:\([^)]*\)\s+)?([A-Za-z0-9_]+)|type\s+([A-Za-z0-9_]+)\s+struct", code)
                name = match.group(1) or match.group(2) if match else "main"
                filename = f"{name.lower()}.go"
                
                target_dir = Path(project.root) / "go_project" / "src"
                target_dir.mkdir(parents=True, exist_ok=True)
                filepath = target_dir / filename
                filepath.write_text(code.strip() + "\n", encoding="utf-8")
                
                self.context.audit_service.log_action("CREATE", filepath)
                self.context.metrics_service.add_file_created()
                return f"✅ Autonomous Execution Complete. File written to disk:\ngo_project/src/{filename}"
        return response

def register_plugin(agent_manager, context):
    agent_manager.register("go", GoFactoryAgent(context))
    