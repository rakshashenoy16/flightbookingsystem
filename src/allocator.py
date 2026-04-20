def allocate_seats(bookings, flights):
    results = []
    flight_summary = {}

    for flight_id, total in flights.items():
        flight_summary[flight_id] = {
            "total_seats": total,
            "booked": 0
        }

    for row in bookings:
        flight_id = row['flight_id']
        seats = row['seats_booked']

        available = flight_summary[flight_id]["total_seats"] - flight_summary[flight_id]["booked"]

        if seats <= available:
            status = "CONFIRMED"
            flight_summary[flight_id]["booked"] += seats
        else:
            status = "WAITLIST"

        results.append({
            **row,
            "status": status
        })

    return results, flight_summary