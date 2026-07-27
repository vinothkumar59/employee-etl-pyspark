import csv
import random

from pathlib import Path
from faker import Faker

fake = Faker("en_IN")

output_file = Path("data/input/employee.csv")

departments = [
    "Data Engineering",
    "IT",
    "Finance",
    "HR",
    "Sales",
    "Marketing"
]

cities = [
    "Chennai",
    "Bangalore",
    "Hyderabad",
    "Pune",
    "Mumbai",
    "Delhi"
]

with output_file.open(
    mode="w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow(
        [
            "employee_id",
            "employee_name",
            "department",
            "city",
            "salary",
            "experience"
        ]
    )

    for employee_id in range(1001, 2001):

        writer.writerow(
            [
                employee_id,
                fake.name(),
                random.choice(departments),
                random.choice(cities),
                random.randint(25000, 150000),
                random.randint(1, 15)
            ]
        )

print("Employee CSV Generated Successfully")