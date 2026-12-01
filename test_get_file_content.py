from functions.get_file_content import get_file_content

def main() -> None:
    print()
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")
    print()

    test1: str = get_file_content("calculator", "main.py")
    print(test1)
    print()

    test2: str = get_file_content("calculator", "pkg/calculator.py")
    print(test2)
    print()

    test3: str = get_file_content("calculator", "/bin/cat")
    print(test3)
    print()
    
    test4: str = get_file_content("calculator", "pkg/does_not_exist.py")
    print(test4)
    print()


if __name__ == "__main__":
    main()