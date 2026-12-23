# Parking System
# Parking Fee Calculator

FREE_MINUTES = 15
FIRST_HOUR = 20000
NEXT_HOUR = 15000
DAILY_CAP = 150000


def calculate_fee(minutes):

    if minutes <= FREE_MINUTES:
        return 0

    hours = (minutes + 59) // 60

    fee = FIRST_HOUR + (hours - 1) * NEXT_HOUR

    if fee > DAILY_CAP:
        fee = DAILY_CAP

    return fee


def main():

    total_cars = 0
    free_cars = 0
    total_revenue = 0

    max_fee = 0
    max_plate = ""

    while True:

        plate = input("Enter car plate (or end): ").strip()

        if plate.lower() == "end":
            break

        if plate == "":
            print("Invalid plate. Try again.")
            continue

        while True:

            try:
                minutes = int(input("Minutes parked: "))

                if minutes <= 0:
                    print("Minutes must be positive.")
                    continue

                break

            except ValueError:
                print("Invalid number. Try again.")

        fee = calculate_fee(minutes)

        print("Parking fee:", fee, "Toman")

        total_cars += 1
        total_revenue += fee

        if fee == 0:
            free_cars += 1

        if fee > max_fee:
            max_fee = fee
            max_plate = plate

    # Final Report

    print("\n========== PARKING REPORT ==========")

    if total_cars == 0:

        print("No cars were recorded.")

    else:

        average_fee = total_revenue / total_cars

        print("Total cars:", total_cars)
        print("Free cars:", free_cars)
        print("Total revenue:", total_revenue, "Toman")
        print("Highest fee:", max_fee, "Toman")
        print("Plate:", max_plate)
        print("Average fee:", average_fee, "Toman")

    print("====================================")


main()