frappe.pages['shipping-estimator-t'].on_page_load = function(wrapper) {
    let page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Shipping Estimator Tool',
        single_column: true
    });

    // Load HTML template into the page
    $(frappe.render_template("shipping_estimator_t", {})).appendTo(page.body);

    // --- Category field as Link to Common Item Category ---
	let category_control = new frappe.ui.form.ControlLink({
		df: {
			fieldname: "est_category",
			options: "Common Item Category",
			label: "Category",
			reqd: 1
		},
		parent: $("#category_field"),
		render_input: true
	});

    // --- Set sensible defaults on load ---
    $("#est_cif").val(100);       // default CIF USD
    $("#est_vol").val(0.1);       // default volume in m³
    $("#est_condition").val("Used"); // default condition

    // --- Auto-fill CIF & Volume when category is selected ---
    category_control.$input.on("change", function() {
        let category = category_control.get_value();
        if (category) {
            frappe.db.get_doc("Common Item Category", category).then(cat => {
                if (cat.default_cif_usd) {
                    $("#est_cif").val(cat.default_cif_usd);
                }
                if (cat.default_volume_m3) {
                    $("#est_vol").val(cat.default_volume_m3);
                }
                // Optional: if you later add "default_condition" to the Doctype
                if (cat.default_condition) {
                    $("#est_condition").val(cat.default_condition);
                }
            });
        }
    });

    // --- Run Estimate Button ---
    $("#run_estimate").on("click", function() {
        let category = category_control.get_value();

        frappe.call({
            method: "frappe.desk.query_report.run",
            args: {
                report_name: "Shipping Estimator",   // reuses your existing report
                filters: {
                    category: category,
                    cif_value_usd: $("#est_cif").val(),
                    volume_m3: $("#est_vol").val(),
                    new_or_used: $("#est_condition").val()
                }
            },
            callback: function(r) {
                if (r.message && r.message.result && r.message.result.length) {
                    let data = r.message.result[0];
					let currency = data.currency || "USD";
                    $("#est_result").html(`
                        <table class="table table-bordered mt-3">
                          <tr><th>Category</th><td>${category}</td></tr>
                          <tr><th>HS Code</th><td>${data.hs_code}</td></tr>
                          <tr><th>Duty Rate</th><td>${data.duty_rate}%</td></tr>
                          <tr><th>Duty Amount</th><td>${currency} ${data.duty_amount}</td></tr>
                          <tr><th>Service Fee</th><td>${currency} ${data.service_fee}</td></tr>
                          <tr><th>Estimate Total</th><td><b>${currency} ${data.estimate_total}</b></td></tr>
                        </table>
                    `);
                } else {
                    $("#est_result").html("<p class='text-danger'>No result found.</p>");
                }
            }
        });
    });
};
