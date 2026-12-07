
TOTAL_SLOTS = 50
parking = [None] * TOTAL_SLOTS


def vehicle_entry(vehicle):
    for i in range(TOTAL_SLOTS):
        if parking[i] is None:
            parking[i] = vehicle
            print("Vehicle parked at slot:", i + 1)
            return

    print("Parking is full!")


def vehicle_exit(vehicle):
    for i in range(TOTAL_SLOTS):
        if parking[i] == vehicle:
            parking[i] = None
            print("Vehicle exited. Slot released:", i + 1)
            return

    print("Vehicle not found!")


def available_slots():
    count = parking.count(None)
    print("Available slots:", count)


while True:
    print("\n1. Vehicle Entry")
    print("2. Vehicle Exit")
    print("3. Available Slots")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        vehicle = input("Enter vehicle number: ")
        vehicle_entry(vehicle)

    elif choice == "2":
        vehicle = input("Enter vehicle number: ")
        vehicle_exit(vehicle)

    elif choice == "3":
        available_slots()

    elif choice == "4":
        break

    else:
        print("Invalid choice!")
