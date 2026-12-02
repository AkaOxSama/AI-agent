from functions.write_file import write_file

def main() -> None:
    test1: str = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(test1)
    print()

    test2: str = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(test2)
    print()
    
    test3: str = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(test3)
    print()

if __name__ == "__main__":
    main()