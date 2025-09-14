// Copyright (c) 2025, Borisut Logistics and contributors
// For license information, please see license.txt

frappe.query_reports["Shipping Estimator"] = {
    "filters": [
        {
            "fieldname": "category",
            "label": __("Category"),
            "fieldtype": "Link",
            "options": "Common Item Category",
            "reqd": 1
        },
        {
            "fieldname": "cif_value_usd",
            "label": __("CIF Value (USD)"),
            "fieldtype": "Currency",
            "reqd": 1
        },
        {
            "fieldname": "volume_m3",
            "label": __("Volume (m³)"),
            "fieldtype": "Float"
        },
        {
            "fieldname": "new_or_used",
            "label": __("Condition"),
            "fieldtype": "Select",
            "options": ["Used", "New"],
            "default": "Used"
        }
    ]
};
