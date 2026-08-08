import csv
from pathlib import Path


CSV_COLUMNS = [
    "name",
    "address",
    "phone",
    "website",
]


def save_leads_to_csv(
    leads: list[dict],
    filename: str = "leads.csv",
) -> str:

    output_directory = Path("output")

    output_directory.mkdir(
        exist_ok=True
    )

    output_path = (
        output_directory / filename
    )

    with output_path.open(
        mode="w",
        newline="",
        encoding="utf-8-sig",
    ) as csv_file:

        writer = csv.DictWriter(
            csv_file,
            fieldnames=CSV_COLUMNS,
        )

        writer.writeheader()

        for lead in leads:

            writer.writerow(
                {
                    column: lead.get(
                        column,
                        "",
                    )
                    for column in CSV_COLUMNS
                }
            )

    print(
        f"CSV file created: "
        f"{output_path}"
    )

    return str(output_path)