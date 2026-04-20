import pandas as pd
from src.validator import validate_booking
from src.allocator import allocate_seats

def process():
    # Read CSV files
    flights_df = pd.read_csv("data/flights.csv")
    bookings_df = pd.read_csv("data/flight_bookings.csv")

    # Clean column names (IMPORTANT)
    flights_df.columns = flights_df.columns.str.strip().str.lower()
    bookings_df.columns = bookings_df.columns.str.strip().str.lower()

    # Create flight dictionary using seat_capacity
    flights = dict(zip(flights_df['flight_id'], flights_df['seat_capacity']))

    valid_bookings = []
    rejected = []

    # Validation
    for _, row in bookings_df.iterrows():
        row_dict = row.to_dict()
        is_valid, msg = validate_booking(row_dict, flights)

        if is_valid:
            valid_bookings.append(row_dict)
        else:
            row_dict["status"] = msg
            rejected.append(row_dict)

    # Seat allocation
    allocated, summary = allocate_seats(valid_bookings, flights)

    final_results = allocated + rejected

    # Save booking report
    pd.DataFrame(final_results).to_csv("output/booking_status_report.csv", index=False)

    # Create flight summary
    summary_list = []
    for fid, data in summary.items():
        remaining = data["total_seats"] - data["booked"]

        summary_list.append({
            "flight_id": fid,
            "total_seats": data["total_seats"],
            "booked": data["booked"],
            "remaining": remaining
        })

    pd.DataFrame(summary_list).to_csv("output/flight_seat_summary.csv", index=False)