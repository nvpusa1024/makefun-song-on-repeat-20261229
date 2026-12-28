import os

LINE = "I have played the same song 214 times since Tuesday; I know the exact breath before the chorus, and I still flinch at the one lyric that sounds like my name."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
