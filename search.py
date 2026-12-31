keyword = input("Search for: ").lower()

with open("notes.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        if keyword in line.lower():
            print(number, line.strip())