# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class HSDutyTable(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		au_levy_percent: DF.Float
		duty_new: DF.Float
		duty_used: DF.Float
		ecowas_levy_percent: DF.Float
		effective_total_percent: DF.Float
		exim_levy_percent: DF.Float
		getfund_percent: DF.Float
		hs_code: DF.Data | None
		item_description: DF.Data | None
		nhil_percent: DF.Float
		processing_fee_percent: DF.Float
		vat_percent: DF.Float
	# end: auto-generated types

	pass
