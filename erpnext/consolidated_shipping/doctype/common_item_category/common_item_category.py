# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class CommonItemCategory(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		category_name: DF.Data | None
		default_cif_usd: DF.Currency
		default_volume_m3: DF.Float
		hs_code: DF.Data | None
		notes: DF.SmallText | None
	# end: auto-generated types

	pass
