from functions.get_file_content import get_file_content

def main():

    res = ""
    res = get_file_content("calculator", "lorem.txt")
    if len(res) > 10_000:
        res = res.split("\n")[-1]
    print(f'Result for \'lorem.txt\' file:\n{res}' + '\n')

    res = ""
    res = get_file_content("calculator", "main.py")
    print(f'Result for \'main.py\' file:\n{res}' + '\n')

    res = ""
    res = get_file_content("calculator", "pkg/calculator.py")
    print(f'Result for \'pkg/calculator.py\' file:\n{res}' + '\n')

    res = ""
    res = get_file_content("calculator", "/bin/cat")
    print(f'Result for \'/bin/cat\' file:\n{res}' + '\n')

    res = ""
    res = get_file_content("calculator", "pkg/does_not_exist.py")
    print(f'Result for \'pkg/does_not_exist.py\' file:\n{res}' + '\n')

if __name__ == "__main__":
    main()
