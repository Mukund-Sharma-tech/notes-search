from pathlib import Path


def search_file(path, keyword):
    found = False
    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            if keyword in line.lower():
                print(f"{path.name}, line {number}: {line.strip()}")
                found = True
    return found


keyword = input("Search for: ").strip().lower()
results = [search_file(path, keyword) for path in Path(".").glob("*.txt")]

if not any(results):
    print("No matches found.")