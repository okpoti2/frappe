# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Consignment(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		arrival_date: DF.Date | None
		arrival_port: DF.Data | None
		bill_status: DF.Literal["Paid", "Not Paid"]
		cargo_description: DF.SmallText | None
		container_number: DF.Data
		container_type: DF.Literal["40 ft reefer", "40 ft dry", "20 ft reefer", "20 ft dry", "Pallets"]
		departure_date: DF.Date
		departure_port: DF.Data
		invoice: DF.Link | None
		line: DF.Link
		shipper: DF.Link
		status: DF.Literal["Draft", "In Transit", "Delivered"]
		vessel: DF.Link
	# end: auto-generated types

	pass
