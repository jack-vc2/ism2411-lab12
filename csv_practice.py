# Reflection
# 1. Python makes it easier to automate repetitive calculations and tasks involvng large data whilst excel makes it more simple to
 # visualize and manipulate data into charts and graphs.

# 2. A shipping warehouse could use append mode to log and record inventory and sales throughout the day. append mode itself could
# help the company retain the history of inventory without overwriting the previous data.


# Exercise 1
import csv
with open ("data/sales.csv", "r") as file:
    print("File opened successfully")

# Exercise 2
with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# Exercise 3
with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print("Header:", header)

    for row in reader:
        print(row)

# Exercise 4
total_revenue = 0 

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        total = price * quantity
        total_revenue = total_revenue + total

        print(f"{product}: {quantity} units * ${price:.2f} = ${total:.2f}")

print(f"Total revenue: ${total_revenue:.2f}")

#Exercise 5 
original_count = 0
written_count = 0

with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    header = next(reader)

    with open("data/sales_summary.csv", "w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["Product", "Price", "Qty", "Total"])

        for row in reader:
            product = row[0]
            price = float(row[1])
            quantity = int(row[2])

            total_revenue = price * quantity
            original_count = original_count + 1

            if total > 100:
                writer.writerow([product, price, quantity, round(total,2)])
                written_count = written_count + 1

print(f"{written_count} out of {original_count} rows written.")

# Exercise 6
dict_total_revenue = 0

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity
        dict_total_revenue = dict_total_revenue + total

        print(f"{product}: {quantity} units * ${price:.2f} = ${total:.2f}")

print(f"Total revenue: ${dict_total_revenue:.2f}")

if dict_total_revenue == total_revenue:
    print("The totals from Exercises 4 and 6 match.")

# Exercise 7
summary = {}

with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity

        if product in summary:
            summary[product] = summary[product] + total
        else:
            summary[product] = total

for product in sorted(summary):
    print(f"{product}: ${summary[product]:.2f}")

# Exercise 8
from datetime import datetime
current_time = datetime.now()

with open("data/run_log.txt", "a") as file:
    file.write(f"{current_time}: Total revenue = ${total_revenue:.2f}\n")

print("Run successfully added to log.")