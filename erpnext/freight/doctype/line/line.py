# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Line(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		description: DF.SmallText | None
		line_email: DF.Data | None
		line_name: DF.Data
	# end: auto-generated types

	pass
