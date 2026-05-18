"""
Bus Reservation System
A Python rewrite of the C++ bus reservation project.
"""

seats = [False] * 30  # False = available, True = booked


# ─────────────────────────── helpers ────────────────────────────

def print_line(ch: str, length: int = 60) -> None:
    print(ch * length)


def print_line_half(ch: str, length: int = 30) -> None:
    print(ch * length, end="")


# ──────────────────────────── classes ───────────────────────────

class Passenger:
    def __init__(self):
        self.name = ""
        self.gmail = ""
        self.phone_number = ""
        self.age = 0
        self.no_of_passengers = 0
        self.gender = ""
        self.booked_seats: list = []

    def input(self) -> None:
        self.name = input("Enter Your Name: ").strip()

        while True:
            try:
                self.age = int(input("Enter Your Age: "))
                break
            except ValueError:
                print("Please enter a valid age.")

        self.gender = input("Enter Your Gender (M/F/Others): ").strip()
        self.phone_number = input("Enter Your Phone Number: +91 ").strip()

        while True:
            try:
                self.no_of_passengers = int(input("Enter The No Of Passengers To Travel: "))
                if self.no_of_passengers < 1:
                    raise ValueError
                break
            except ValueError:
                print("Please enter a valid number of passengers (>= 1).")

        self.gmail = input("Enter Your Gmail ID: ").strip()

    def select_seats(self) -> bool:
        display_seat_map()
        print(f"Select {self.no_of_passengers} seat(s):")

        for i in range(self.no_of_passengers):
            while True:
                try:
                    seat_no = int(input(f"Enter Seat No for Passenger {i + 1} (1-30): "))
                except ValueError:
                    print("Invalid input. Please enter a number between 1 and 30.")
                    continue

                if seat_no < 1 or seat_no > 30:
                    print("Invalid seat number. Booking cancelled.")
                    return False

                if seats[seat_no - 1]:
                    print(f"Seat {seat_no} is already booked! Booking cancelled.")
                    return False

                if seat_no in self.booked_seats:
                    print(f"You already selected seat {seat_no}. Booking cancelled.")
                    return False

                self.booked_seats.append(seat_no)
                break

        for s in self.booked_seats:
            seats[s - 1] = True

        return True

    def display(self) -> None:
        print(f"Name       : {self.name}")
        print(f"Age        : {self.age}")
        print(f"Gender     : {self.gender}")
        print(f"Phone      : +91 {self.phone_number}")
        print(f"Passengers : {self.no_of_passengers}")
        print(f"Gmail      : {self.gmail}")
        print(f"Seats      : {' '.join(str(s) for s in self.booked_seats)}")

    def receipt(self) -> None:
        filename = "passenger_receipt.txt"
        lines = [
            "=" * 60,
            "-" * 14 + " PASSENGER DETAILS " + "-" * 15,
            "=" * 60,
            f"Name            : {self.name}",
            f"Age             : {self.age}",
            f"Gender          : {self.gender}",
            f"Phone Number    : +91 {self.phone_number}",
            f"No Of Passengers: {self.no_of_passengers}",
            f"Gmail Id        : {self.gmail}",
            f"Booked Seats    : {' '.join(str(s) for s in self.booked_seats)}",
            "=" * 60,
        ]

        with open(filename, "w") as f:
            f.write("\n".join(lines) + "\n")

        print(f"Receipt saved as {filename}")


class Bus:
    def __init__(self):
        self.boarding_station = ""
        self.destination_station = ""
        self.departure_time = ""

    def admin_input(self) -> None:
        self.boarding_station = input("Enter Boarding Station: ").strip()
        self.destination_station = input("Enter Destination: ").strip()
        self.departure_time = input("Enter Departure Time: ").strip()

    def display(self) -> None:
        print(f"Route : {self.boarding_station} --> {self.destination_station}")
        print(f"Time  : {self.departure_time}")


# ──────────────────────────── seat map ──────────────────────────

def display_seat_map() -> None:
    print_line('-')
    print("SEAT MAP:  [O] = Available   [X] = Booked")
    print_line('-')

    for i in range(30):
        marker = "[X]" if seats[i] else "[O]"
        num = str(i + 1).zfill(2)
        print(f"{marker}{num}  ", end="")
        if (i + 1) % 6 == 0:
            print()

    print()
    print_line('-')


# ──────────────────────────── portals ───────────────────────────

def passenger_portal(passengers: list, buses: list) -> None:
    print_line('=')
    print_line_half('-', 23)
    print("PASSENGER MENU")
    print_line('-', 23)
    print_line('=')
    print("1. Book A Bus Seat")
    print("2. Check Status")
    print("3. Print / Download Bus Ticket")
    print("4. Back")

    try:
        choice = int(input("Enter Your Choice: "))
    except ValueError:
        print("Invalid choice.")
        return

    if choice == 1:
        if not buses:
            print("No buses available at the moment. Please try again later.")
            return

        print_line('-')
        print("---- AVAILABLE BUSES ----")
        print_line('-')
        for i, bus in enumerate(buses):
            print(f"\nBus {i + 1}:")
            bus.display()
        print_line('-')

        try:
            bus_choice = int(input("Enter Bus Number To Book: "))
        except ValueError:
            print("Invalid input.")
            return

        if bus_choice < 1 or bus_choice > len(buses):
            print("Invalid bus number.")
            return

        p = Passenger()
        p.input()

        if not p.select_seats():
            return

        p.receipt()
        passengers.append(p)
        print("\nBooking Successful!")

    elif choice == 2:
        if not passengers:
            print("No bookings found.")
        else:
            print_line('-')
            print("---- ALL BOOKINGS ----")
            print_line('-')
            for i, p in enumerate(passengers):
                print(f"\nPassenger {i + 1}:")
                p.display()
                print_line('-')

    elif choice == 3:
        if not passengers:
            print("No bookings to print.")
        else:
            passengers[-1].receipt()

    elif choice == 4:
        print("Going back...")

    else:
        print("Invalid choice.")


def admin_portal(buses: list) -> None:
    password = input("Enter Admin Password: ").strip()

    if password != "190707":
        print("Access Denied! Wrong Password.")
        return

    print("Authentication Completed!!")
    print_line('=')
    print_line_half('-', 25)
    print("ADMIN MENU")
    print_line('-', 25)
    print_line('=')
    print("1. Add Bus")
    print("2. Remove Bus")
    print("3. View All Buses")
    print("4. Back")

    try:
        choice = int(input("Enter Your Choice: "))
    except ValueError:
        print("Invalid choice.")
        return

    if choice == 1:
        bus = Bus()
        bus.admin_input()
        buses.append(bus)
        print("Bus added successfully!")

    elif choice == 2:
        if not buses:
            print("No buses to remove.")
            return

        print_line('-')
        for i, bus in enumerate(buses):
            print(f"\nBus {i + 1}:")
            bus.display()
        print_line('-')

        try:
            index = int(input("Enter Bus Number To Remove: "))
        except ValueError:
            print("Invalid input.")
            return

        if 1 <= index <= len(buses):
            buses.pop(index - 1)
            print("Bus removed successfully!")
        else:
            print("Invalid bus number.")

    elif choice == 3:
        if not buses:
            print("No buses available.")
        else:
            print_line('-')
            print("---- ALL BUSES ----")
            print_line('-')
            for i, bus in enumerate(buses):
                print(f"\nBus {i + 1}:")
                bus.display()
                print_line('-')

    elif choice == 4:
        print("Going back...")

    else:
        print("Invalid choice.")


# ────────────────────────────── main ────────────────────────────

def main() -> None:
    passengers = []
    buses = []

    while True:
        print_line('=')
        print("   BUS RESERVATION SYSTEM")
        print_line('=')
        print("1. Passenger Portal")
        print("2. Admin Portal")
        print("3. Exit")
        print_line('-')

        try:
            person_type = int(input("Enter Your Choice: "))
        except ValueError:
            print("Invalid option.")
            input("\nPress Enter To Continue...")
            continue

        if person_type == 1:
            passenger_portal(passengers, buses)
        elif person_type == 2:
            admin_portal(buses)
        elif person_type == 3:
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

        input("\nPress Enter To Continue...")


if __name__ == "__main__":
    main()
