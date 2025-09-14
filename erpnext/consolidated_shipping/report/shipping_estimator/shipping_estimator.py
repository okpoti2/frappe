# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import flt

# Try importing shared helper
try:
    from erpnext.consolidated_shipping.doctype.quick_estimate.quick_estimate import calculate_estimate
except ImportError:
    def calculate_estimate(doc):
        if not doc.hs_code:
            return doc
        doc.currency = settings.default_currency or "USD"
        hs = frappe.get_doc("HS Duty Table", doc.hs_code)
        base_duty = flt(hs.duty_used) if doc.new_or_used == "Used" else flt(hs.duty_new)
        duty_rate = (
            base_duty
            + flt(hs.vat_percent) + flt(hs.nhil_percent)
            + flt(hs.getfund_percent) + flt(hs.au_levy_percent)
            + flt(hs.ecowas_levy_percent) + flt(hs.exim_levy_percent)
            + flt(hs.processing_fee_percent)
        )
        doc.duty_rate = duty_rate
        doc.duty_amount = flt(doc.cif_value_usd) * duty_rate / 100
        settings = frappe.get_single("Shipping Settings")
        vol = flt(doc.volume_m3)
        base = (vol * flt(settings.per_cbm_rate)) + flt(settings.fixed_fee)
        doc.service_fee = base * (1 + flt(settings.default_margin) / 100)
        doc.estimate_total = doc.service_fee + doc.duty_amount
        return doc


def execute(filters=None):
    if not filters:
        return [], []

    # 1. Resolve category → HS code
    if not filters.get("category"):
        frappe.throw("Please select a Category")
    cat = frappe.get_doc("Common Item Category", filters["category"])

    # 2. Create temporary QuickEstimate-like doc
    qe = frappe.new_doc("Quick Estimate")
    qe.hs_code = cat.hs_code
    qe.cif_value_usd = flt(filters.get("cif_value_usd") or cat.default_cif_usd)
    qe.volume_m3 = flt(filters.get("volume_m3") or cat.default_volume_m3)
    qe.new_or_used = filters.get("new_or_used") or "Used"

    # 3. Run calculation (NOT before_save!)
    calculate_estimate(qe)

    # 4. Define report columns
    columns = [
		{"label": "Category", "fieldname": "category", "fieldtype": "Data", "width": 160},
		{"label": "HS Code", "fieldname": "hs_code", "fieldtype": "Data", "width": 120},
		{"label": "Duty Rate (%)", "fieldname": "duty_rate", "fieldtype": "Percent", "width": 120},
		{"label": "Duty Amount", "fieldname": "duty_amount", "fieldtype": "Currency", "options": "currency", "width": 150},
		{"label": "Service Fee", "fieldname": "service_fee", "fieldtype": "Currency", "options": "currency", "width": 150},
		{"label": "Estimate Total", "fieldname": "estimate_total", "fieldtype": "Currency", "options": "currency", "width": 180},
		{"label": "Currency", "fieldname": "currency", "fieldtype": "Link", "options": "Currency", "width": 100},
	]

    # 5. One row of results
    data = [{
        "category": cat.category_name,
        "hs_code": qe.hs_code,
        "duty_rate": qe.duty_rate,
        "duty_amount": qe.duty_amount,
        "service_fee": qe.service_fee,
        "estimate_total": qe.estimate_total,
    }]

    return columns, data



def get_columns() -> list[dict]:
	"""Return columns for the report.

	One field definition per column, just like a DocType field definition.
	"""
	return [
		{
			"label": _("Column 1"),
			"fieldname": "column_1",
			"fieldtype": "Data",
		},
		{
			"label": _("Column 2"),
			"fieldname": "column_2",
			"fieldtype": "Int",
		},
	]


def get_data() -> list[list]:
	"""Return data for the report.

	The report data is a list of rows, with each row being a list of cell values.
	"""
	return [
		["Row 1", 1],
		["Row 2", 2],
	]
