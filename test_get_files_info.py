from functions.get_files_info import get_files_info

def main() -> None:
    test1: str = get_files_info("calculator", ".")
    test2: str = get_files_info("calculator", "pkg")
    test3: str = get_files_info("calculator", "/bin")
    test4: str = get_files_info("calculator", "../")
    print()
    display_info(test1, ".")
    display_info(test2, "pkg")
    display_info(test3, "/bin")
    display_info(test4, "../")


def display_info(test: str, directory: str) -> None:
    dir_name = directory
    if directory == ".":
        dir_name = "current"

    print(f"Result for {dir_name} directory:")
    print(test)
    print()


if __name__ == "__main__":
    main()