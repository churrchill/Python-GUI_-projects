import zipfile
import pathlib
import os


def zip_creator(dest, files_path):
    zip_path = os.path.join(dest, "compressed.zip")
    with zipfile.ZipFile(zip_path, "w") as f:
        for file in files_path.split(";"):
            print(f"Adding: {file}")
            f.write(file, arcname=os.path.basename(file))


if __name__ == "__main__":
    zip_creator("dest" + r"\compressed.zip", "cli.py;db.txt")