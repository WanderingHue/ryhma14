from pathlib import Path
from unittest.mock import patch
import app
from export import Export


class AppLibrary:

    def __init__(self):
        self.bib = Path(__file__).resolve().parent / "tests" / "test_robot.bib"

    def reset_bib_file(self):
        self.bib.write_text("", encoding="utf-8")

    def run_app_with_input(self, *lines):
        with patch.object(Export, "get_file_path", return_value=self.bib), \
                patch("builtins.input", side_effect=list(lines)):
            app.main()

    def bib_file_should_contain(self, text):
        content = self.bib.read_text(encoding="utf-8")
        if text not in content:
            raise AssertionError(f"'{text}' not found in:\n{content}")
