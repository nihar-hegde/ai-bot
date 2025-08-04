from functions.run_python import run_python_file

def run_test(working_directory, file_path, args=None):
    if args is None:
        args = []
    print(f"\nRunning {file_path} with args {args}:")
    result = run_python_file(working_directory, file_path, args)
    print(result)

if __name__ == "__main__":
    run_test("calculator", "main.py")
    run_test("calculator", "main.py", ["3 + 5"])
    run_test("calculator", "tests.py")
    run_test("calculator", "../main.py")
    run_test("calculator", "nonexistent.py")
