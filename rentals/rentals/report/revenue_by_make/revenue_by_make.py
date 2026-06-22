# Copyright (c) 2026, XYZ and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
	print("---"*20)
	print(filters)
	columns = [{
		"fieldname" : "make",
		"label": "Make",
		"fieldtype": "data"
	},{
		"fieldname" : "total_revenue",
		"label": "Total Revenue",
		"fieldtype": "currency",
		"options": "AED"
	}]

	data = frappe.get_all(
		"Ride Booking",
		fields = ["SUM(total_amount) as total_revenue", "vehicle.make"],
		filters = {"docstatus":1}, group_by = "make"
	)

	chart = {
		"data": {
			"labels": [x.make for x in data],
			"datasets": [{"values": [x.total_revenue for x in data]}],
		},
		"type": "bar",
	}
	return columns, data, "Here is the Report", chart
