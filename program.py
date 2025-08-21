def modify_file_content(content):
    """Modify the content before writing to a new file (example: uppercase)."""
    return content.upper()   # You can change this logic (e.g., replace words)


def main():
    # Ask the user for filename
    filename = input("Enter the filename to read: ")

    try:
        # Try reading the file
        with open(filename, "r") as file:
            content = file.read()

        # Modify content
        modified_content = modify_file_content(content)

        # Create new file with _modified suffix
        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"File modified successfully! New file created: {new_filename}")

    except FileNotFoundError:
        print("❌ Error: The file was not found. Please check the filename.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"❌ Unexpected error occurred: {e}")


# Run the program
if __name__ == "__main__":
    main()
