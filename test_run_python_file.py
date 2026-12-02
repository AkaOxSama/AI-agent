from functions.run_python_file import run_python_file

def main() -> None:
    test1: str = run_python_file("calculator", "main.py")
    print(test1)
    space_out_print()
    
    test2: str = run_python_file("calculator", "main.py", ["3 + 5"])
    print(test2)
    space_out_print()

    test3: str = run_python_file("calculator", "tests.py")
    print(test3)
    space_out_print()

    test4: str = run_python_file("calculator", "../main.py")
    print(test4)
    space_out_print()

    test5: str = run_python_file("calculator", "nonexistent.py")
    print(test5)
    space_out_print()

    test6: str = run_python_file("calculator", "lorem.txt")
    print(test6)
    space_out_print()


def space_out_print() -> None:
    print()
    print("----------")
    print()

if __name__ == "__main__":
    main()