# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ConsignmentInvoice(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from erpnext.freight.doctype.consignment_invoice_item.consignment_invoice_item import ConsignmentInvoiceItem
		from frappe.types import DF

		amended_from: DF.Link | None
		balance_due: DF.Currency
		bill_to: DF.Data | None
		container_no: DF.Data | None
		currency: DF.Link | None
		invoice_date: DF.Date
		invoice_no: DF.Data
		items: DF.Table[ConsignmentInvoiceItem]
		notes: DF.SmallText | None
		paid_amount: DF.Currency
		port_of_discharge: DF.Data | None
		ship_to: DF.Data | None
		vessel: DF.Data | None
	# end: auto-generated types

	pass
