frappe.pages['shipper-summary-view'].on_page_load = function(wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Shipper Summary',
		single_column: true
	});
}