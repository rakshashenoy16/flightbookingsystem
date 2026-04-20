import unittest
from src.validator import validate_booking
from src.allocator import allocate_seats

class TestBooking(unittest.TestCase):

    def test_invalid_flight_rejected(self):
        flights = {"F101": 100}
        row = {"flight_id": "F999", "seats_booked": 5, "booking_date": "2026-04-01"}
        valid, _ = validate_booking(row, flights)
        self.assertFalse(valid)

    def test_negative_seats_rejected(self):
        flights = {"F101": 100}
        row = {"flight_id": "F101", "seats_booked": -5, "booking_date": "2026-04-01"}
        valid, _ = validate_booking(row, flights)
        self.assertFalse(valid)

    def test_seat_allocation(self):
        flights = {"F101": 100}
        bookings = [{"flight_id": "F101", "seats_booked": 10}]
        result, _ = allocate_seats(bookings, flights)
        self.assertEqual(result[0]["status"], "CONFIRMED")

    def test_waitlist_logic(self):
        flights = {"F101": 10}
        bookings = [{"flight_id": "F101", "seats_booked": 20}]
        result, _ = allocate_seats(bookings, flights)
        self.assertEqual(result[0]["status"], "WAITLIST")

    def test_remaining_seats_calculation(self):
        flights = {"F101": 100}
        bookings = [{"flight_id": "F101", "seats_booked": 30}]
        _, summary = allocate_seats(bookings, flights)
        remaining = summary["F101"]["total_seats"] - summary["F101"]["booked"]
        self.assertEqual(remaining, 70)

if __name__ == "__main__":
    unittest.main()