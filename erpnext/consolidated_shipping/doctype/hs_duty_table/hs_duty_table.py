# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

import frappe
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

	def calculate_goods_item(item_doc, method):
		hs = frappe.get_doc("HS Duty Table", item_doc.item_type)
		
		duty_rate = hs.duty_new if item_doc.new_or_used == "New" else hs.duty_used
		duty_rate += hs.vat_percent + hs.nhil_percent + hs.getfund_percent \
					+ hs.au_levy_percent + hs.ecowas_levy_percent \
					+ hs.exim_levy_percent + hs.processing_fee_percent
		
		item_doc.duty_rate = duty_rate
		item_doc.duty_amount = (item_doc.cif_value_usd or 0) * duty_rate/100

		settings = frappe.get_single("Shipping Settings")
		base = (item_doc.volume_m3 or 0) * settings.per_cbm_rate + settings.fixed_fee
		margin = item_doc.margin_percent or settings.default_margin
		item_doc.service_base = base
		item_doc.service_charge = base * (1 + margin/100)
		item_doc.item_total = item_doc.service_charge + item_doc.duty_amount

