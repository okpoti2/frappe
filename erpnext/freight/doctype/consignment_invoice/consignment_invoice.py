# Copyright (c) 2025, Borisut Logistics and contributors
# For license information, please see license.txt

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
        bill_to: DF.Link | None
        consignment: DF.Link | None
        currency: DF.Link | None
        invoice_date: DF.Date
        invoice_no: DF.Data | None
        invoice_total: DF.Currency
        items: DF.Table[ConsignmentInvoiceItem]
        notes: DF.SmallText | None
        paid_amount: DF.Currency
        port_of_discharge: DF.Data | None
        ship_to: DF.Data | None
        status: DF.Literal["Draft", "Paid", "Partially Paid", "Overdue", "Cancelled", "Submitted"]
    # end: auto-generated types

    def after_insert(self):
        if not self.invoice_no or self.invoice_no == "Generating...":
            self.db_set('invoice_no', f"INV: {self.name.upper()}")
