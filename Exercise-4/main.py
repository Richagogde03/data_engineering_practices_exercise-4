import os
import json
import csv
import glob

OUTPUT_DIR = "output_csvs" 

def flatten_json(data, parent_key='', sep='_'):
    """
    Recursively flattens a nested JSON dictionary.
    """
    items = []
    for k, v in data.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_json(v, new_key, sep=sep).items())
        elif isinstance(v, list):
            for i, item in enumerate(v):
                if isinstance(item, dict):
                    items.extend(flatten_json(item, f"{new_key}{sep}{i}", sep=sep).items())
                else:
                    items.append((f"{new_key}{sep}{i}", item))
        else:
            items.append((new_key, v))
    return dict(items)


def convert_json_to_csv(json_path, output_dir):
    """
    Converts a single JSON file to a CSV file with flattened data.
    Saves all CSVs into a single output directory.
    """
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    if isinstance(data, list):
        flattened_data = [flatten_json(item) for item in data]
    else:
        flattened_data = [flatten_json(data)]

    os.makedirs(output_dir, exist_ok=True)

    base_name = os.path.basename(json_path)
    csv_filename = os.path.splitext(base_name)[0] + ".csv"
    csv_path = os.path.join(output_dir, csv_filename)

    headers = sorted({key for row in flattened_data for key in row.keys()})

    with open(csv_path, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()
        writer.writerows(flattened_data)

    print(f"Converted: {json_path} → {csv_path}")


def main():
    json_files = glob.glob('data/**/*.json', recursive=True)
    if not json_files:
        print("No JSON files found in data directory.")
        return

    print(f"Found {len(json_files)} JSON files.\n")

    for json_file in json_files:
        convert_json_to_csv(json_file, OUTPUT_DIR)

    print(f"\nAll CSVs saved inside: {OUTPUT_DIR}/")


if __name__ == "__main__":
    main()
