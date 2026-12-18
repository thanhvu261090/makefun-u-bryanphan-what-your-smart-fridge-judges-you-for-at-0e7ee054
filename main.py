import os

# One original fridge line for the family group chat: premise first
# (fourth opening, 2 AM), punchline saved for the final words.
ENTRY = "Fourth 2 AM opening: stop pulling my door like the leftovers might pay out."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
