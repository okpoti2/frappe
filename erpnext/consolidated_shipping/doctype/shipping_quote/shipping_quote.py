# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ShippingQuote(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from erpnext.consolidated_shipping.doctype.shipping_quote_item.shipping_quote_item import ShippingQuoteItem
		from frappe.types import DF

		address: DF.SmallText | None
		contact: DF.Data | None
		customer: DF.Data | None
		grand_total_outlay: DF.Currency
		items: DF.Table[ShippingQuoteItem]
		quote_date: DF.Date | None
		total_customs_charges: DF.Currency
		total_service_charges: DF.Currency
	# end: auto-generated types

	pass
