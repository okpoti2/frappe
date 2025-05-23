import frappe
from frappe.utils import getdate, fmt_money

def execute(filters=None):
    columns = [
        {"label": "Consignment", "fieldname": "consignment", "fieldtype": "Link", "options": "Consignment", "width": 180},
        {"label": "Invoice", "fieldname": "invoice", "fieldtype": "Link", "options": "Consignment Invoice", "width": 180},
        {"label": "Date", "fieldname": "invoice_date", "fieldtype": "Date", "width": 100},
        {"label": "Total", "fieldname": "invoice_total", "fieldtype": "Currency", "width": 120},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 100},
    ]

    conditions = []
    values = {}

    if filters.get("shipper"):
        conditions.append("ci.bill_to = %(shipper)s")
        values["shipper"] = filters["shipper"]

    if filters.get("start_date") and filters.get("end_date"):
        conditions.append("ci.invoice_date BETWEEN %(start_date)s AND %(end_date)s")
        values["start_date"] = getdate(filters["start_date"])
        values["end_date"] = getdate(filters["end_date"])

    where_clause = " AND ".join(conditions)
    if where_clause:
        where_clause = "WHERE " + where_clause

    # Get Consignment and Invoice data
    data = frappe.db.sql(f"""
        SELECT
            c.name AS consignment,
            ci.name AS invoice,
            ci.invoice_date,
            ci.invoice_total,
            ci.status
        FROM `tabConsignment` c
        LEFT JOIN `tabConsignment Invoice` ci ON ci.consignment = c.name
        {where_clause}
        ORDER BY ci.invoice_date DESC
    """, values, as_dict=True)

    if not data:
        return columns, [{"invoice": "No data found for selected filters"}]

    # Count consignments created in that period (using creation field)
    consignment_count = frappe.db.count("Consignment", {
        "shipper": filters.get("shipper"),
        "creation": ["between", [filters["start_date"], filters["end_date"]]]
    })

    # --- Totals Summary ---
    total = sum(row.invoice_total or 0 for row in data)
    by_status = {}

    for row in data:
        status = row.status or "Unknown"
        by_status[status] = by_status.get(status, 0) + (row.invoice_total or 0)

    summary = [
        {"label": "Total Invoiced", "value": fmt_money(total)},
        {"label": "Consignments Created", "value": str(consignment_count)}
    ]

    for status, amount in by_status.items():
        summary.append({
            "label": f"{status} Total",
            "value": fmt_money(amount)
        })

    # --- Chart ---
    chart = {
        "data": {
            "labels": list(by_status.keys()),
            "datasets": [{
                "name": "Total by Status",
                "values": [round(amount, 2) for amount in by_status.values()]
            }]
        },
        "type": "bar"
    }

    return columns, data, None, chart, summary
