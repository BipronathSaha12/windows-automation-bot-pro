# file manager for handling file operations
import os
import datetime

class FileManager:
    @staticmethod
    
    def create_file(file_path, content):
        with open(file_path, 'w') as f:
            f.write(content)
        @staticmethod
        
        def save_file(file_path, content):
            with open(file_path, 'w') as f: 
                f.write(content)
        @staticmethod
        
        def read_file(file_path):
            if not os.path.exists(file_path):
                return None
                with open(file_path, 'r') as f:
                    return f.read()
        @staticmethod
    
        def delete_file(file_path):
            if os.path.exists(file_path):
                os.remove(file_path)
        @staticmethod
        
        def file_exists(file_path):
            return os.path.exists(file_path)
    
    