try:
    filename = input("Enter the file name: ")

    with open(filename, "r") as file:
        lines = file.readlines()

    items = 0
    free_items = 0
    amount = 0
    discount = 0

    for line in lines:
        line = line.strip()

        if line == "":
            continue

        name, price = line.split()

        if name.lower() == "discount":
            discount = int(price)
        elif price.lower() == "free":
            free_items += 1
        else:
            items += 1
            amount += int(price)

    print("No of items purchased:", items)
    print("No of free items:", free_items)
    print("Amount to pay:", amount)
    print("Discount given:", discount)
    print("Final amount paid:", amount - discount)

except FileNotFoundError:
    print("File not found")
except ValueError:
    print("Invalid data in file")
except Exception as e:
    print("Error:", e)