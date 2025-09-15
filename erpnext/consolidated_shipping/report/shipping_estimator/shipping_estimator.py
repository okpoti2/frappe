# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import flt

def execute(filters=None):
    filters = frappe._dict(filters or {})

    # --- pull HS Duty record directly ---
    hs = frappe.get_doc("HS Duty Table", filters.get("hs_code") or frappe.db.get_value(
        "Common Item Category", filters.get("category"), "hs_code"
    ))
    if not hs:
        frappe.log_error(f"Missing HS Code for category {filters.get('category')}", "Estimator Error")
        return [], [{"hs_code": "", "duty_rate": 0, "duty_amount": 0, 
                 "service_fee": 0, "estimate_total": 0, "currency": "USD"}]

    # decide duty rate
    base_duty = hs.duty_used if filters.get("new_or_used") == "Used" else hs.duty_new
    duty_rate = (base_duty or 0) + (hs.vat_percent or 0) + (hs.nhil_percent or 0) \
                + (hs.getfund_percent or 0) + (hs.au_levy_percent or 0) \
                + (hs.ecowas_levy_percent or 0) + (hs.exim_levy_percent or 0) \
                + (hs.processing_fee_percent or 0)

    cif = flt(filters.get("cif_value_usd") or 0)
    duty_amount = cif * duty_rate / 100

    # shipping settings
    settings = frappe.get_single("Shipping Settings")
    vol = flt(filters.get("volume_m3") or 0)
    base = (vol * (settings.per_cbm_rate or 0)) + (settings.fixed_fee or 0)
    service = base * (1 + (settings.default_margin or 0)/100)

    total = duty_amount + service

    # return like a report
    columns = [
        {"label": "HS Code", "fieldname": "hs_code", "fieldtype": "Data"},
        {"label": "Duty Rate", "fieldname": "duty_rate", "fieldtype": "Percent"},
        {"label": "Duty Amount", "fieldname": "duty_amount", "fieldtype": "Currency"},
        {"label": "Service Fee", "fieldname": "service_fee", "fieldtype": "Currency"},
        {"label": "Estimate Total", "fieldname": "estimate_total", "fieldtype": "Currency"},
        {"label": "Currency", "fieldname": "currency", "fieldtype": "Data"},
    ]

    data = [{
        "hs_code": hs.name,
        "duty_rate": duty_rate,
        "duty_amount": duty_amount,
        "service_fee": service,
        "estimate_total": total,
        "currency": "USD"   # or pull from Shipping Settings if you want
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
