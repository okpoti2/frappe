frappe.ui.form.on('Consignment', {
    refresh(frm) {
        // Example: Add a custom button
        frm.add_custom_button('Create Invoice', () => {
            frappe.msgprint('Coming soon: Link to invoice creation!');
        });
    }
});
