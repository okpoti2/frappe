# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class VehicleDutyTable(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		age_category: DF.Literal["0 - 5 yrs", "6 - 10 yrs", "> 10 yrs"]
		duty_percent: DF.Float
		engine_cc_range: DF.Data | None
		hs_code: DF.Data | None
		nhil_percent: DF.Float
		other_levies: DF.Float
		vat_percent: DF.Float
		vehicle_type: DF.Literal["Passenger Car", "SUV / Station Wagon", "Pickup / Light Truck", "Van / Minivan", "Bus (Commercial Passenger)", "Truck (Medium/Heavy Duty)", "Motorcycle / Scooter", "Special Vehicle"]
	# end: auto-generated types

	pass
