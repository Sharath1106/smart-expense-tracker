import csv

def export_to_csv(expenses: list[tuple], filename: str="Expenses_export.csv"):
    """Export a list of expense tuples to a CSV file."""
    headers=["ID","Amount","Category","Description","Date"]

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer= csv.writer(file)
        writer.writerow(headers)
        writer.writerows(expenses)

    return filename