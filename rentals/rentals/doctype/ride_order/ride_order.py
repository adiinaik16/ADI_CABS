# Copyright (c) 2026, XYZ and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import validate_email_address


class RideOrder(Document):
    def validate(self):
        if not self.rate:
            self.rate = frappe.db.get_single_value("Rentals Settings", "standard_rate")
        total_distance = 0
        for item in self.items:
            total_distance += item.distance
        self.total_amount = total_distance * self.rate

    def validate(self):
        validate_email_address(self.customer_email, throw=True)

    def after_insert(self):
        frappe.sendmail(
            recipients=["adityanaik243@gmail.com"],
            subject=f"New Ride Booking from {self.customer_name}",
            message=f"""
            <h3>New Ride Booking Received</h3>

            <b>Customer Name:</b> {self.customer_name}<br>
            <b>Email:</b> {self.customer_email}<br>
            <b>Phone:</b> {self.customer_number}<br>
            <b>Vehicle:</b> {self.vehicle}<br>
            <b>Pickup Time:</b> {self.pickup_time}<br>
            <b>Total Amount:</b> ₹{self.total_amount}
            """,
            reply_to=self.customer_email
        )