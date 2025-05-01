frappe.ui.form.on('Consignment', {
    refresh: function(frm) {
        // Show a message when the form is loaded (not new)
        if (!frm.is_new()) {
            frappe.msgprint(__('Consignment Loaded'));
        }

        // Example: Disable a field if status is "Complete"
        if (frm.doc.status === "Complete") {
            frm.set_df_property('receipt_number', 'read_only', 1);
        }
    },

    status: function(frm) {
        // Example: Alert when status is changed
        frappe.msgprint(__('Status changed to: ') + frm.doc.status);
    }
});
