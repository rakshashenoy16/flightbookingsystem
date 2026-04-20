from datetime import datetime

def validate_booking(row, flights):
    # Check flight exists
    if row['flight_id'] not in flights:
        return False, "Invalid Flight"

    # Check seats > 0
    if row['seats_booked'] <= 0:
        return False, "Invalid Seats"

    # Check date valid
    try:
        datetime.strptime(row['booking_date'], "%Y-%m-%d")
    except:
        return False, "Invalid Date"

    return True, "Valid"