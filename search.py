keyword = input("Search for: ").strip().lower()
found = False

with open("notes.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        if keyword in line.lower():
            print(number, line.strip())
            found = True

if not found:
    print("No matches found.")