from functions.get_file_content import get_file_content

get_file_content("calculator", "lorem.txt")
get_file_content("calculator", "main.py")
get_file_content("calculator", "pkg/calculator.py")
get_file_content("calculator", "/bin/cat") # Should produce an error about being outside the permitted working directory
get_file_content("calculator", "pkg/does_not_exist.py") # Should produce an error about file not found or not a regular file