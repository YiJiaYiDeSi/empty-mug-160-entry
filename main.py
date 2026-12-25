import os

TEXT = (
    "3:02. it's me. empty since 11:17. you've refilled Marco's "
    "bottle twice and watered the plant. the plant. i've drafted "
    "my resignation."
)

def main():
    assert len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(TEXT + "\n")
    print(TEXT)

if __name__ == "__main__":
    main()
