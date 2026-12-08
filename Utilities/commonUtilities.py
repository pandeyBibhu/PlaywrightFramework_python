from tkinter.filedialog import Open
from pathlib import Path
import json


class Utilities:

    def readFile(self):

        file_path = Path(__file__).parent.parent / "TestData" / "credentials.json"

        try:
            with open(file_path, "r") as file:
                data = json.load(file)

            return data

        except FileNotFoundError:
            print(f"File not found: {file_path}")
            raise

        except json.JSONDecodeError:
            print("Invalid JSON format in credentials.json")
            raise
