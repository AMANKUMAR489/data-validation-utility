import csv

def validate_data(file_name):
    missing_rows = 0
    duplicate_rows = 0
    unique_records = set()

    with open(file_name, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)

        for row in reader:
            # Check for missing values
            if "" in row:
                missing_rows += 1

            # Check for duplicate rows
            row_tuple = tuple(row)
            if row_tuple in unique_records:
                duplicate_rows += 1
            else:
                unique_records.add(row_tuple)

    print("----- Validation Report -----")
    print("Rows with Missing Values:", missing_rows)
    print("Duplicate Rows:", duplicate_rows)


if __name__ == "__main__":
    validate_data("data.csv")

