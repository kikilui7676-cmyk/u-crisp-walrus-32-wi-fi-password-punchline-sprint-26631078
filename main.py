import os

ENTRY = 'The sticky note under the router says "Wi-Fi password: see other sticky note" \u2014 the other one says "see first sticky note."'

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
