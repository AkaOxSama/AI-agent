from functions.get_files_info import get_files_info, FileData

def main() -> None:
    test1: str | dict[str, dict[str, FileData]] = get_files_info("calculator", ".")
    test2: str | dict[str, dict[str, FileData]] = get_files_info("calculator", "pkg")
    test3: str | dict[str, dict[str, FileData]] = get_files_info("calculator", "/bin")
    test4: str | dict[str, dict[str, FileData]] = get_files_info("calculator", "../")

    print_test(test1)
    print_test(test2)
    print_test(test3)
    print_test(test4)


# Helper function to print test
def print_test(test: str | dict[str, dict[str, FileData]]) -> None:
    if isinstance(test, str):
        print(test)
        print()
    else:
        for dir_name, files in test.items():
            print(f"Result for {dir_name} directory:")

            for filename, (size, is_dir) in files.items():
                print(f"  - {filename}: file_size={size} bytes, is_dir={is_dir}")

        print()





if __name__ == "__main__":
    main()