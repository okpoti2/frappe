frappe.pages['shipping-estimator-t'].on_page_load = function(wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Shipping Estimator Tool',
		single_column: true
	});
}