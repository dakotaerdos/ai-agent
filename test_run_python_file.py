from functions.run_python_file import run_python_file

def main():
    print(f'Result for calculator/main.py:\n{run_python_file("calculator", "main.py")}')
    print(f'Result for calculator/main.py with additional args:\n{run_python_file("calculator", "main.py", ["3 + 5"])}')
    print(f'Result for calculator/tests.py:\n{run_python_file("calculator", "tests.py")}')
    print(f'Result for calculator/../main.py:\n{run_python_file("calculator", "../main.py")}')
    print(f'Result for calculator/nonexiistent.py:\n{run_python_file("calculator", "nonexistent.py")}')
    print(f'Result for calculator/lorem.txt:\n{run_python_file("calculator", "lorem.txt")}')


if __name__ == "__main__":
    main()
