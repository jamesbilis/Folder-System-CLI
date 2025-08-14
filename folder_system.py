import json
import os


class Folder:
    def __init__(self, name, parent=None):
        self.name = name
        self.files = []
        self.subfolders = []
        self.parent = parent

    def add_file(self, file_name):
        self.files.append(file_name)

    def add_subfolder(self, folder):
        for sub in self.subfolders:
            if sub.name.lower() == folder.name.lower():
                print(f"Folder '{folder.name}' already exists!")
                return
        folder.parent = self
        self.subfolders.append(folder)

    def select_folder(self, folder_name):
        folder_name = folder_name.strip().lower()
        for sub in self.subfolders:
            if sub.name.strip().lower() == folder_name:
                return sub
        return None

    def find_folder_recursive(self, folder_name):
        folder_name = folder_name.strip().lower()
        for sub in self.subfolders:
            if sub.name.strip().lower() == folder_name:
                return sub
        for sub in self.subfolders:
            result = sub.find_folder_recursive(folder_name)
            if result:
                return result
        return None

    def __count_files(self):
        count = len(self.files)
        for sub in self.subfolders:
            count += sub.__count_files()
        return count

    def __len__(self):
        return self.__count_files()

    def __eq__(self, other):
        if isinstance(other, str):
            return self.name == other
        return False

    def __str__(self):
        def structure(folder, indent=0):
            result = "  " * indent + f"--Folder: {folder.name}\n"
            for file in folder.files:
                result += "  " * (indent + 1) + f"--File: {file}\n"
            for sub in folder.subfolders:
                result += structure(sub, indent + 1)
            return result
        return structure(self)

    def to_dict(self):
        return {
            "name": self.name,
            "files": self.files,
            "subfolders": [sub.to_dict() for sub in self.subfolders]
        }

    @staticmethod
    def from_dict(data):
        folder = Folder(data["name"])
        folder.files = data["files"]
        folder.subfolders = [Folder.from_dict(sub) for sub in data["subfolders"]]
        for sub in folder.subfolders:
            sub.parent = folder
        return folder

    def export_to_disk(self, path):
        folder_path = os.path.join(path, self.name)
        os.makedirs(folder_path, exist_ok=True)
        for file in self.files:
            file_path = os.path.join(folder_path, file)
            with open(file_path, "w") as f:
                f.write("")
        for sub in self.subfolders:
            sub.export_to_disk(folder_path)


def main():
    print("\nWelcome to the Folder System! Please make a selection from the menu below.")
    if os.path.exists("folder_data.json"):
        with open("folder_data.json", "r") as f:
            data = json.load(f)
            root = Folder.from_dict(data)
            print("Folder system loaded from file.")
    else:
        root = Folder("Start Folder")

    current = root

    while True:
        print("\n=== Menu ===")
        print(f"== Current Folder: {current.name} ==")
        print("1) Add File")
        print("2) Add Folder")
        print("3) Select Folder")
        print("4) Print Folder")
        print("5) Export Folder Structure to Disk")
        print("6) Go Back to Parent Folder")
        print("0) Exit")
        choice = input("\nMenu Selection: ")

        if choice == "1":
            file_name = input("Got it, you'd like to add a file! Please enter the file name: ")
            current.add_file(file_name)

        elif choice == "2":
            folder_name = input("Got it, you'd like to create a new folder! Please create a folder name: ")
            new_folder = Folder(folder_name)
            current.add_subfolder(new_folder)

        elif choice == "3":
            if not current.subfolders:
                print("There are no subfolders to select from in this folder.")
            else:
                print("Subfolders in this folder:")
                for idx, sub in enumerate(current.subfolders, start=1):
                    print(f" {idx}) {sub.name}")

                raw = input("Enter the subfolder NAME or NUMBER: ").strip()
                selected = None

                if raw.isdigit():
                    i = int(raw)
                    if 1 <= i <= len(current.subfolders):
                        selected = current.subfolders[i - 1]
                    else:
                        print(f"Number '{i}' is out of range 1..{len(current.subfolders)}")
                else:
                    target = raw.strip().lower()
                    for sub in current.subfolders:
                        if sub.name.strip().lower() == target:
                            selected = sub
                            break

                if selected is not None:
                    current = selected
                    print(f"Now in folder: {current.name}")
                else:
                    print(f"Subfolder '{raw}' not found in {current.name}.")
                    print("Tips:")
                    print(" - Pick by number from the list above; or")
                    print(" - Make sure the folder name matches exactly.")
                    print(" - Try copying and pasting the folder name from the list above.")

        elif choice == "4":
            print(current)

        elif choice == "5":
            export_path = input(
                "Enter the path where you'd like to export (or leave blank for current folder): ").strip()
            if not export_path:
                export_path = os.getcwd()
            root.export_to_disk(export_path)
            print(f"Exported folder structure to: {os.path.join(export_path, root.name)}")

        elif choice == "6":
            if current.parent:
                current = current.parent
                print(f"Moved back to parent folder: {current.name}")
            else:
                print("You are already at the root folder.")

        elif choice == "0":
            with open("folder_data.json", "w") as f:
                json.dump(root.to_dict(), f, indent=2)
            print("Folder system saved! See you next time!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
