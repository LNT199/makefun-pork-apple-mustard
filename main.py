import os

ENTRY = "Sear 2 pork chops 5 min a side until fat crisps; fry 1 sliced apple in the pan fat till caramel-edged, stir in 1 tbsp mustard — glossy bistro pan sauce."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
