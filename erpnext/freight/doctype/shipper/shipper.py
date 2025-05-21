# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Shipper(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		address: DF.SmallText
		contact_person: DF.Data | None
		email: DF.Data | None
		phone: DF.Data
		shipper_name: DF.Data
	# end: auto-generated types

	pass
