import os

ENTRY = "Fry one egg hot till the edges turn crisp and lacy, spoon on chili crisp, and the yolk breaks molten gold into sizzling, crunchy, fiery oil — aroma hits before the fork does."

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
