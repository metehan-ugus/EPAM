import os
import shutil
import uuid

class TempDir:
    def __enter__(self):
        self.old_dir = os.getcwd()
        
        self.temp_dir = f"temp_{uuid.uuid4().hex}"
        
        os.mkdir(self.temp_dir)
        
        os.chdir(self.temp_dir)
        
        return self.temp_dir

    def __exit__(self, exc_type, exc_val, exc_tb):
        os.chdir(self.old_dir)
        
        shutil.rmtree(self.temp_dir)
        
        return False

