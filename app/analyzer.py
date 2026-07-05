def segment_customers(data):

    low = 0
    medium = 0
    high = 0

    print("\n----- Customer Segmentation Report -----\n")

    for customer, age, city, purchase in data:

        purchase = float(purchase)

        if purchase < 3000:
            segment = "Low Value"
            low += 1

        elif purchase <= 8000:
            segment = "Medium Value"
            medium += 1

        else:
            segment = "High Value"
            high += 1

        print(f"{customer} ({city})")
        print(f"Purchase: ₹{purchase}")
        print(f"Segment : {segment}\n")

    print("----- Summary -----")
    print("Low Value Customers   :", low)
    print("Medium Value Customers:", medium)
    print("High Value Customers  :", high)