import tempfile
import os

def work_in_temp_directory():
    with tempfile.TemporaryDirectory() as temp_dir:
        print("Временная директория:", temp_dir)

        file_path = os.path.join(temp_dir, "example.txt")
        with open(file_path, "w") as f:
            f.write("Привет из временной директории!")

        print("Файл создан:", file_path)

# пример использования
work_in_temp_directory()
