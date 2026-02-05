"""Flight Tracker - Display flight information and generate QR code.

Track flights with real-time departure/arrival information and scannable QR codes.
"""

import sys
if "core" not in sys.path: sys.path.append("core")
from core import app
import lvgl as lv
import time

# Mock flight database - in a real implementation, this would query a flight API
FLIGHT_DATABASE = {
    "AA1234": {
        "airline": "American Airlines",
        "flight": "AA1234",
        "from": "DFW",
        "from_city": "Dallas",
        "to": "LAX",
        "to_city": "Los Angeles",
        "departure": "14:30",
        "arrival": "16:45",
        "status": "On Time",
        "gate": "A12",
        "terminal": "C",
        "url": "https://flightaware.com/live/flight/AA1234"
    },
    "UA567": {
        "airline": "United Airlines",
        "flight": "UA567",
        "from": "ORD",
        "from_city": "Chicago",
        "to": "SFO",
        "to_city": "San Francisco",
        "departure": "09:15",
        "arrival": "11:45",
        "status": "Delayed",
        "gate": "B8",
        "terminal": "1",
        "url": "https://flightaware.com/live/flight/UA567"
    },
    "DL890": {
        "airline": "Delta Air Lines",
        "flight": "DL890",
        "from": "ATL",
        "from_city": "Atlanta",
        "to": "JFK",
        "to_city": "New York",
        "departure": "18:00",
        "arrival": "20:30",
        "status": "Boarding",
        "gate": "T5",
        "terminal": "S",
        "url": "https://flightaware.com/live/flight/DL890"
    },
    "WN123": {
        "airline": "Southwest Airlines",
        "flight": "WN123",
        "from": "DAL",
        "from_city": "Dallas Love",
        "to": "HOU",
        "to_city": "Houston Hobby",
        "departure": "07:00",
        "arrival": "08:15",
        "status": "Departed",
        "gate": "15",
        "terminal": "Main",
        "url": "https://flightaware.com/live/flight/WN123"
    }
}

class FlightTrackerApp(app.App):
    def __init__(self):
        super().__init__("Flight Tracker")
        self.screen = None
        self.current_flight = "AA1234"  # Default flight
        self.flight_list = list(FLIGHT_DATABASE.keys())
        self.flight_index = 0

        # UI elements
        self.airline_label = None
        self.flight_label = None
        self.route_label = None
        self.time_label = None
        self.status_label = None
        self.gate_label = None
        self.qr_code = None

    def enter(self, on_exit=None):
        self.on_exit = on_exit

        # Create screen
        self.screen = lv.obj()
        self.screen.set_style_bg_color(lv.color_white(), 0)
        lv.screen_load(self.screen)

        # Title
        title = lv.label(self.screen)
        title.set_text("Flight Tracker")
        title.set_style_text_color(lv.color_black(), 0)
        title.align(lv.ALIGN.TOP_MID, 0, 5)
        try:
            title.set_style_text_font(lv.font_montserrat_18, 0)
        except:
            try:
                title.set_style_text_font(lv.font_montserrat_16, 0)
            except:
                pass

        # Create left panel for flight info
        info_panel = lv.obj(self.screen)
        info_panel.set_size(250, 230)
        info_panel.set_pos(5, 30)
        info_panel.set_style_bg_opa(0, 0)
        info_panel.set_style_border_width(0, 0)
        info_panel.set_style_pad_all(5, 0)

        # Flight number (large)
        self.flight_label = lv.label(info_panel)
        self.flight_label.set_style_text_color(lv.color_black(), 0)
        self.flight_label.align(lv.ALIGN.TOP_LEFT, 0, 0)
        try:
            self.flight_label.set_style_text_font(lv.font_montserrat_28, 0)
        except:
            try:
                self.flight_label.set_style_text_font(lv.font_montserrat_24, 0)
            except:
                pass

        # Airline name
        self.airline_label = lv.label(info_panel)
        self.airline_label.set_style_text_color(lv.color_black(), 0)
        self.airline_label.align(lv.ALIGN.TOP_LEFT, 0, 35)
        try:
            self.airline_label.set_style_text_font(lv.font_montserrat_12, 0)
        except:
            try:
                self.airline_label.set_style_text_font(lv.font_montserrat_10, 0)
            except:
                pass

        # Route
        self.route_label = lv.label(info_panel)
        self.route_label.set_style_text_color(lv.color_black(), 0)
        self.route_label.align(lv.ALIGN.TOP_LEFT, 0, 55)
        try:
            self.route_label.set_style_text_font(lv.font_montserrat_16, 0)
        except:
            try:
                self.route_label.set_style_text_font(lv.font_montserrat_14, 0)
            except:
                pass

        # Departure/Arrival times
        self.time_label = lv.label(info_panel)
        self.time_label.set_style_text_color(lv.color_black(), 0)
        self.time_label.align(lv.ALIGN.TOP_LEFT, 0, 95)
        try:
            self.time_label.set_style_text_font(lv.font_montserrat_14, 0)
        except:
            try:
                self.time_label.set_style_text_font(lv.font_montserrat_12, 0)
            except:
                pass

        # Status
        self.status_label = lv.label(info_panel)
        self.status_label.set_style_text_color(lv.color_black(), 0)
        self.status_label.align(lv.ALIGN.TOP_LEFT, 0, 145)
        try:
            self.status_label.set_style_text_font(lv.font_montserrat_16, 0)
        except:
            try:
                self.status_label.set_style_text_font(lv.font_montserrat_14, 0)
            except:
                pass

        # Gate info
        self.gate_label = lv.label(info_panel)
        self.gate_label.set_style_text_color(lv.color_black(), 0)
        self.gate_label.align(lv.ALIGN.TOP_LEFT, 0, 175)
        try:
            self.gate_label.set_style_text_font(lv.font_montserrat_14, 0)
        except:
            try:
                self.gate_label.set_style_text_font(lv.font_montserrat_12, 0)
            except:
                pass

        # QR Code panel (right side)
        qr_panel = lv.obj(self.screen)
        qr_panel.set_size(130, 130)
        qr_panel.set_pos(265, 70)
        qr_panel.set_style_bg_color(lv.color_white(), 0)
        qr_panel.set_style_border_width(1, 0)
        qr_panel.set_style_border_color(lv.color_black(), 0)
        qr_panel.set_style_pad_all(5, 0)

        # QR Code label
        qr_label = lv.label(self.screen)
        qr_label.set_text("Scan for info")
        qr_label.set_style_text_color(lv.color_black(), 0)
        qr_label.align(lv.ALIGN.TOP_RIGHT, -35, 205)
        try:
            qr_label.set_style_text_font(lv.font_montserrat_10, 0)
        except:
            pass

        # Create QR code object
        try:
            self.qr_code = lv.qrcode(qr_panel)
            self.qr_code.set_size(110)
            self.qr_code.set_dark_color(lv.color_black())
            self.qr_code.set_light_color(lv.color_white())
            self.qr_code.align(lv.ALIGN.CENTER, 0, 0)
        except Exception as e:
            # If QR code creation fails, show error message
            error_label = lv.label(qr_panel)
            error_label.set_text("QR code\nunavailable")
            error_label.set_style_text_color(lv.color_black(), 0)
            error_label.set_style_text_align(lv.TEXT_ALIGN.CENTER, 0)
            error_label.align(lv.ALIGN.CENTER, 0, 0)
            try:
                error_label.set_style_text_font(lv.font_montserrat_10, 0)
            except:
                pass
            self.qr_code = None

        # Instructions
        info_label = lv.label(self.screen)
        info_label.set_text("LEFT/RIGHT: Change Flight | ESC: Exit")
        info_label.set_style_text_color(lv.color_black(), 0)
        info_label.align(lv.ALIGN.BOTTOM_MID, 0, -5)
        try:
            info_label.set_style_text_font(lv.font_montserrat_10, 0)
        except:
            pass

        # Setup input
        import input
        if input.driver and input.driver.group:
            input.driver.group.remove_all_objs()
            input.driver.group.add_obj(self.screen)
            lv.group_focus_obj(self.screen)

        self.screen.add_event_cb(self.on_key, lv.EVENT.KEY, None)

        # Display initial flight
        self.update_flight_display()

    def update_flight_display(self):
        """Update all labels with current flight information."""
        flight_code = self.flight_list[self.flight_index]
        flight_data = FLIGHT_DATABASE[flight_code]

        # Update labels
        self.flight_label.set_text(flight_data["flight"])
        self.airline_label.set_text(flight_data["airline"])

        route_text = f"{flight_data['from']} -> {flight_data['to']}\n{flight_data['from_city']} -> {flight_data['to_city']}"
        self.route_label.set_text(route_text)

        time_text = f"Depart: {flight_data['departure']}\nArrive: {flight_data['arrival']}"
        self.time_label.set_text(time_text)

        self.status_label.set_text(f"Status: {flight_data['status']}")

        gate_text = f"Gate: {flight_data['gate']} | Term: {flight_data['terminal']}"
        self.gate_label.set_text(gate_text)

        # Update QR code with flight URL
        if self.qr_code:
            try:
                self.qr_code.update(flight_data["url"], len(flight_data["url"]))
            except Exception as e:
                # If update fails, just skip it
                pass

    def on_key(self, e):
        key = e.get_key()

        if key == lv.KEY.ESC:
            self.exit()
            if self.on_exit:
                self.on_exit()

        elif key == lv.KEY.RIGHT:
            # Next flight
            self.flight_index = (self.flight_index + 1) % len(self.flight_list)
            self.update_flight_display()
            lv.refr_now(None)

        elif key == lv.KEY.LEFT:
            # Previous flight
            self.flight_index = (self.flight_index - 1) % len(self.flight_list)
            self.update_flight_display()
            lv.refr_now(None)

    def exit(self):
        if self.screen:
            self.screen.delete()
            self.screen = None
        self.airline_label = None
        self.flight_label = None
        self.route_label = None
        self.time_label = None
        self.status_label = None
        self.gate_label = None
        self.qr_code = None
