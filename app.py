import streamlit as st
from datetime import date

# ---------------- Backend ---------------- #
class Hotel:
    def __init__(self):
        self.rooms = {
            201: {"type": "Standard", "price": 2000},
            202: {"type": "Standard", "price": 2000},
            203: {"type": "Deluxe", "price": 3500},
            204: {"type": "Deluxe", "price": 3500},
            205: {"type": "Suite", "price": 5000},
            206: {"type": "Suite", "price": 5000},
        }

        self.available_rooms = list(self.rooms.keys())
        self.booked_rooms = {}

    def book_room(self, room, name, checkin, checkout):
        if room in self.available_rooms:
            self.available_rooms.remove(room)
            self.booked_rooms[room] = {
                "name": name,
                "checkin": checkin,
                "checkout": checkout
            }
            return True
        return False

    def cancel_room(self, room):
        if room in self.booked_rooms:
            del self.booked_rooms[room]
            self.available_rooms.append(room)
            return True
        return False


# ---------------- Session ---------------- #
if "hotel" not in st.session_state:
    st.session_state.hotel = Hotel()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

hotel = st.session_state.hotel


# ---------------- Page Config ---------------- #
st.set_page_config(page_title="Luxury Hotel", page_icon="🏨", layout="wide")
# ---------------- Login System ---------------- #
# ---------------- Sidebar ---------------- #
st.sidebar.title("🏨 Hotel System")

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Rooms", "Book Room", "Cancel Booking"]
)


# ---------------- Dashboard ---------------- #
if menu == "Dashboard":

    st.title("📊 Hotel Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Rooms", len(hotel.rooms))
    col2.metric("Available Rooms", len(hotel.available_rooms))
    col3.metric("Booked Rooms", len(hotel.booked_rooms))

    st.image("https://images.unsplash.com/photo-1566073771259-6a8506099945")


# ---------------- Rooms ---------------- #
elif menu == "Rooms":

    st.title("🛏️ Room Types")

    cols = st.columns(3)

    for i, room in enumerate(hotel.rooms):

        with cols[i % 3]:

            room_data = hotel.rooms[room]

            st.image("https://images.unsplash.com/photo-1611892440504-42a792e24d32")

            st.subheader(f"Room {room}")
            st.write("Type:", room_data["type"])
            st.write("Price: ₹", room_data["price"])

            if room in hotel.available_rooms:
                st.success("Available")
            else:
                st.error("Booked")


# ---------------- Book Room ---------------- #
elif menu == "Book Room":

    st.title("🛎️ Book Your Stay")

    name = st.text_input("Guest Name")

    room = st.selectbox("Select Room", hotel.available_rooms)

    checkin = st.date_input("Check-in Date", date.today())
    checkout = st.date_input("Check-out Date")

    if st.button("Confirm Booking"):

        success = hotel.book_room(room, name, checkin, checkout)

        if success:
            st.success("Booking Confirmed!")
            st.balloons()
        else:
            st.error("Room not available")


# ---------------- Cancel Booking ---------------- #
elif menu == "Cancel Booking":

    st.title("❌ Cancel Reservation")

    if hotel.booked_rooms:

        room = st.selectbox("Select Room", list(hotel.booked_rooms.keys()))

        if st.button("Cancel Booking"):

            if hotel.cancel_room(room):
                st.success("Booking Cancelled")
                st.rerun()

    else:
        st.info("No bookings yet")