def read_and_write_files():
    # Ask for file name
    file_name = input("Enter the file name: ")

    try:
        # Open and read the file
        with open(file_name, 'r') as file:
            content = file.read()

        # Modify content
        modified_content = content.upper()

        # Write to a new file
        new_filename = 'modified_' + file_name
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)

        print(f"File modified and saved to {new_filename}")

    except FileNotFoundError:
        print("File not found. Please check the file name and try again.")

# Run the function
read_and_write_files()
