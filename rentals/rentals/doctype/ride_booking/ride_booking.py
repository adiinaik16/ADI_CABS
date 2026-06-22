# Copyright (c) 2026, XYZ and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document



class RideBooking(Document):
	def validate(self):
		if not self.rate:
			self.rate = frappe.db.get_single_value("Rentals Settings", "standard_rate")
		total_distance = 0
		for item in self.items:
			total_distance += item.distance
		self.total_amount = total_distance * self.rate

	def on_submit(self):
		driver = frappe.get_doc("Driver", self.driver)
		vehicle = frappe.get_doc("Vehicle", self.vehicle)

		frappe.sendmail(
			recipients=[driver.driver_email],
			subject="New Ride Assigned",
			message=f"""
			<h3>You have been assigned a new ride.</h3>

			Order : {self.order}<br>
			Vehicle: {vehicle.make} {vehicle.model}<br>
			"""
		)

	