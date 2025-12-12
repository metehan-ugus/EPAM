import os

class Cd:
    def __init__(self, new_dir: str):
        if not os.path.isdir(new_dir):
            raise ValueError(f"'{new_dir}' is not a valid directory.")
        self.new_dir = new_dir
        self.old_dir = None

    def __enter__(self):
        self.old_dir = os.getcwd()
        os.chdir(self.new_dir)
        return self.new_dir

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.old_dir:
            os.chdir(self.old_dir)
        return False

