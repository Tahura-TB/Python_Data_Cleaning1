import csv

with open("sample.csv", "r") as file:
    reader = csv.DictReader(file)
    data = list(reader)
    fields = reader.fieldnames

count = 0

for row in data:
    for key in fields:
        if row[key] == "":
            row[key] = "N/A"
            count += 1

with open("cleaned.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(data)

with open("report.txt", "w") as file:
    file.write("Data Cleaning Report\n")
    file.write("Total rows: " + str(len(data)) + "\n")
    file.write("Missing values: " + str(count))

print("Data cleaned successfully!")
print("Report generated successfully!")