import os
import shutil

# Ask user for folder path
SOURCE_FOLDER = input(
    "Enter folder path to organize: "
)


# File categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"]
}


def get_category(extension):
    """
    Return category based on file extension
    """

    for category, extensions in FILE_TYPES.items():

        if extension.lower() in extensions:
            return category

    return "Others"


def move_file(file_path, destination_folder, file_name):
    """
    Move file safely with duplicate handling
    """

    # Create folder if not exists
    os.makedirs(destination_folder, exist_ok=True)

    # Full destination path
    destination_path = os.path.join(
        destination_folder,
        file_name
    )

    # Split file name and extension
    file_base, file_extension = os.path.splitext(file_name)

    counter = 1

    # Handle duplicate file names
    while os.path.exists(destination_path):

        new_file_name = (
            f"{file_base}_{counter}{file_extension}"
        )

        destination_path = os.path.join(
            destination_folder,
            new_file_name
        )

        counter += 1

    # Move file
    shutil.move(file_path, destination_path)

    print(
        f"Moved: "
        f"{os.path.basename(destination_path)} "
        f"-> "
        f"{os.path.basename(destination_folder)}"
    )


def organize_files():
    """
    Organize files into categorized folders
    """

    # Check if folder exists
    if not os.path.exists(SOURCE_FOLDER):
        print("Folder does not exist.")
        return

    try:

        # Get all files
        files = os.listdir(SOURCE_FOLDER)

        for file_name in files:

            file_path = os.path.join(
                SOURCE_FOLDER,
                file_name
            )

            # Skip folders
            if os.path.isdir(file_path):
                continue

            # Get file extension
            _, extension = os.path.splitext(file_name)

            # Get category
            category = get_category(extension)

            # Destination folder path
            destination_folder = os.path.join(
                SOURCE_FOLDER,
                category
            )

            # Move file
            move_file(
                file_path,
                destination_folder,
                file_name
            )

        print("\nOrganization Complete!")

    except PermissionError:
        print("Permission denied.")

    except Exception as error:
        print(f"Unexpected Error: {error}")


# Run program
if __name__ == "__main__":
    organize_files()