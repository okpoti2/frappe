# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ShippingSettings(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		default_currency: DF.Data | None
		default_margin: DF.Float
		fixed_fee: DF.Currency
		per_cbm_rate: DF.Currency
		vehicle_fee: DF.Currency
	# end: auto-generated types

	pass
