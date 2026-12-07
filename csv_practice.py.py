# AI USE: Debugger (helped fix exercise, 1, 2, 3, 7, 8)

# REFLECTION
#
# Q1: Python is able to run the same pipeline automatically on new files that allows it to handle millions of rows. On excel, I would have to redo a lot of steps by hand and a lot slower with large files. Excel is better for smaller work where you need a better visual while python is better for larger repetive tasks. 

# Q2: This could be useful for a function that records sales transactions as them take place. It would be important to keep a record of all transactions for accounting and auditing purposes. The append mode allows you to add new transactions to the end of the file without overwriting previous records, ensuring thay you always have a complete history of all the sales.

# Exercise 1
print("Exercise 1")
with open(FILE) as f:
    print("sales.csv opened without errors")

# Exercise 2
print("\nExercise 2")
with open(FILE) as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)  # every value is a string, even the numbers

# Exercise 3
print("\nExercise 3")
with open(FILE) as f:
    reader = csv.reader(f)
    header = next(reader)  # skips the header so the loop starts at the first data row
    print("Header:", header)
    for row in reader:
        print(row)

# Exercise 4
print("\nExercise 4")
total_revenue = 0
with open(FILE) as f:
    reader = csv.reader(f)
    next(reader)
    for product, price, quantity in reader:
        price = float(price)       # convert strings to numbers
        quantity = int(quantity)
        total = price * quantity
        total_revenue += total
        print(f"{product}: {quantity} units × ${price:.2f} = ${total:.2f}")
print(f"Total revenue: ${total_revenue:.2f}")

# Exercise 5
print("\nExercise 5")
original_count = 0
written_count = 0
with open(FILE) as f_in, open("data/cleaned.csv", "w", newline="") as f_out:
    reader = csv.reader(f_in)
    writer = csv.writer(f_out)
    next(reader)
    writer.writerow(["Product", "Price", "Qty", "Total"])
    for product, price, quantity in reader:
        original_count += 1
        total = float(price) * int(quantity)
        if total > 100:  # keep only orders over $100
            writer.writerow([product, price, quantity, f"{total:.2f}"])
            written_count += 1
print(f"Wrote {written_count} of {original_count} rows to data/cleaned.csv")

# Exercise 6
print("\nExercise 6")
dict_total = 0
with open(FILE) as f:
    for row in csv.DictReader(f):
        dict_total += float(row["price"]) * int(row["quantity"])
print(f"Total revenue with DictReader: ${dict_total:.2f}")
print("Matches Exercise 4:", round(dict_total, 2) == round(total_revenue, 2))
# csv.reader is simple and fast, good for small files where column positions never change.
# DictReader is easier to read and safer if columns get reordered, since you use names not indexes.

# Exercise 7
print("\nExercise 7")
summary = {}
with open(FILE) as f:
    for row in csv.DictReader(f):
        revenue = float(row["price"]) * int(row["quantity"])
        summary[row["product"]] = summary.get(row["product"], 0) + revenue  # accumulate repeat products
for product in sorted(summary):
    print(f"{product}: ${summary[product]:.2f}")

# Exercise 8
print("\nExercise 8")
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open("data/run_log.txt", "a") as log:  # "a" appends instead of overwriting
    log.write(f"{timestamp} - total revenue: ${total_revenue:.2f}\n")
print("Logged this run to data/run_log.txt")