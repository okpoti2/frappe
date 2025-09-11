# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ShippingQuoteItem(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		cif_value: DF.Currency
		cif_value_2: DF.Currency
		description: DF.Data | None
		duty_amount: DF.Currency
		duty_rate_percent: DF.Float
		height_cm: DF.Float
		hs_code: DF.Data | None
		item_total: DF.Currency
		item_type: DF.Link | None
		length_2: DF.Float
		length_cm: DF.Float
		new_or_used: DF.Literal["New", "Used"]
		parent: DF.Data
		parentfield: DF.Data
		parenttype: DF.Data
		service_base: DF.Currency
		service_charge: DF.Currency
		volume_m3: DF.Float
		width_cm: DF.Float
	# end: auto-generated types

	pass
