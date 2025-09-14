# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import flt
from frappe.model.document import Document


def calculate_estimate(doc):
    """Shared function to calculate duty, fees, and totals for a Quick Estimate-like doc"""
    if not doc.hs_code:
        return doc

    # Fetch HS Duty record
    hs = frappe.get_doc("HS Duty Table", doc.hs_code)

    # Duty base depends on new/used
    base_duty = flt(hs.duty_used) if doc.new_or_used == "Used" else flt(hs.duty_new)

    # Aggregate total duty rate
    duty_rate = (
        base_duty
        + flt(hs.vat_percent) + flt(hs.nhil_percent)
        + flt(hs.getfund_percent) + flt(hs.au_levy_percent)
        + flt(hs.ecowas_levy_percent) + flt(hs.exim_levy_percent)
        + flt(hs.processing_fee_percent)
    )

    doc.duty_rate = duty_rate
    doc.duty_amount = flt(doc.cif_value_usd) * duty_rate / 100

    # Shipping settings
    settings = frappe.get_single("Shipping Settings")
    vol = flt(doc.volume_m3)
    base = (vol * flt(settings.per_cbm_rate)) + flt(settings.fixed_fee)
    doc.service_fee = base * (1 + flt(settings.default_margin) / 100)
    doc.estimate_total = doc.service_fee + doc.duty_amount

    return doc

class QuickEstimate(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		category: DF.Link | None
		cif_value_usd: DF.Currency
		description: DF.Data | None
		duty_amount: DF.Currency
		duty_rate: DF.Float
		estimate_total: DF.Currency
		height_cm: DF.Float
		hs_code: DF.Data | None
		length_cm: DF.Float
		new_or_used: DF.Literal["Used", "New"]
		service_fee: DF.Currency
		volume_m3: DF.Float
		width_cm: DF.Float
        # end: auto-generated types
    
	def before_save(self):
		calculate_estimate(self)

	def calculate_estimate_error(self):
		# Fetch HS Duty Table record
		try:
			hs = frappe.get_doc("HS Duty Table", self.hs_code)
		except frappe.DoesNotExistError:
			frappe.throw(f"HS Code {self.hs_code} not found in HS Duty Table")

		# Pick duty_new or duty_used
		base_duty = flt(hs.duty_used) if self.new_or_used == "Used" else flt(hs.duty_new)

		# Total duty rate
		duty_rate = (
			base_duty
			+ flt(hs.vat_percent)
			+ flt(hs.nhil_percent)
			+ flt(hs.getfund_percent)
			+ flt(hs.au_levy_percent)
			+ flt(hs.ecowas_levy_percent)
			+ flt(hs.exim_levy_percent)
			+ flt(hs.processing_fee_percent)
		)
		self.duty_rate = duty_rate

		# Duty amount = CIF * duty_rate%
		self.duty_amount = flt(self.cif_value_usd) * duty_rate / 100.0

		# Shipping settings
		settings = frappe.get_single("Shipping Settings")
		vol = flt(self.volume_m3)
		base = (vol * flt(settings.per_cbm_rate)) + flt(settings.fixed_fee)
		service = base * (1 + flt(settings.default_margin) / 100.0)

		self.service_fee = service
		self.estimate_total = self.service_fee + self.duty_amount

