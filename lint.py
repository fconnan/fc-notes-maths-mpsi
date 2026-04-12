from pathlib import Path

class Main:
    def __init__(self):
        self.root = Path(__file__).parent

    def update_latex_parentheses(self, text: str) -> str:
        text = text.replace(r"\(", "$")
        text = text.replace(r"\)", "$")
        text = text.replace(r"\[", "$$")
        text = text.replace(r"\]", "$$")
        return text

    def run(self):
        for path in self.root.rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            new_text = self.update_latex_parentheses(text)
            if new_text != text:
                print(f"Update {path}")
                path.write_text(new_text, encoding="utf-8")

Main().run()