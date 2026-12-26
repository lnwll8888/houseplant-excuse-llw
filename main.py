import os

SENTENCE = "In my defense, you left me a self-watering spike, a sunny windowsill, and three weeks alone to realize I was in a long-distance relationship with someone on a beach."

def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
