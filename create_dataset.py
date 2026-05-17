import csv


def create_small_dataset(file_path="small_dataset.csv"):
    rows = [
        {"number_1": 1, "number_2": 10},
        {"number_1": 2, "number_2": 20},
        {"number_1": 3, "number_2": 30},
        {"number_1": 4, "number_2": 40},
        {"number_1": 5, "number_2": 50},
    ]

    # Excel em português normalmente usa ';' como separador de colunas.
    with open(file_path, "w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=["number_1", "number_2"],
            delimiter=";",
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Dataset created: {file_path}")


if __name__ == "__main__":
    create_small_dataset()
