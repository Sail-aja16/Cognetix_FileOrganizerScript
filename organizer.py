import os
import shutil

def organize_files(folder_path):
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            extension = file.split('.')[-1]

            folder_name = extension.upper() + "_FILES"
            destination_folder = os.path.join(folder_path, folder_name)

            if not os.path.exists(destination_folder):
                os.makedirs(destination_folder)

            shutil.move(file_path, os.path.join(destination_folder, file))

    print("Files organized successfully!")

folder = input("Enter folder path to organize: ")
organize_files(folder)
