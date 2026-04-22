from functions.write_file import write_file

def main():

    res = ""
    res = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f'Result for \'lorem.txt\' file:\n{res}' + '\n')

    res = ""
    res = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f'Result for \'pkg/morelorem.txt\' file:\n{res}' + '\n')

    res = ""
    res = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f'Result for \'/tmp/temp.txt\' file:\n{res}' + '\n')


if __name__ == "__main__":
    main()
