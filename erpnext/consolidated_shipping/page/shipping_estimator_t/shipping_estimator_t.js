frappe.pages['shipping-estimator-t'].on_page_load = function (wrapper) {
    let page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Shipping Estimator Tool',
        single_column: true
    });

    $(frappe.render_template("shipping_estimator_t", {})).appendTo(page.body);

    // --- Keep track of ControlLinks for categories ---
    let category_controls = [];

    // --- Function to create an item row ---
    function addItemRow() {
        let rowId = "item_" + Date.now();
        $("#items_container").append(`
    <div class="row g-3 mb-2 item-row p-2 border rounded" id="${rowId}">
        <div class="col-md-4 category_field">
        </div>
        <div class="col-md-2">
            <label class="form-label">CIF (USD)</label>
            <input type="number" class="form-control cif" value="100">
        </div>
        <div class="col-md-2">
            <label class="form-label">Volume (m³)</label>
            <input type="number" step="0.01" class="form-control vol" value="0.1">
        </div>
        <div class="col-md-2">
            <label class="form-label">Condition</label>
            <select class="form-control condition">
                <option value="Used">Used</option>
                <option value="New">New</option>
            </select>
        </div>
        <div class="col-md-2 d-flex align-items-end">
            <button class="btn btn-sm btn-outline-danger remove_item">✖</button>
        </div>
    </div>
`);


        // Turn category into Link field and keep reference
        let row = $("#" + rowId);
        let ctrl = new frappe.ui.form.ControlLink({
            df: {
                fieldname: "est_category",
                options: "Common Item Category",
                label: "Category",
                reqd: 1
            },
            parent: row.find(".category_field"),
            render_input: true
        });

        category_controls.push({ id: rowId, control: ctrl });
    }

    // Add first row by default
    addItemRow();

    // Add new row
    $(document).on("click", "#add_item", function () {
        addItemRow();
    });

    // Remove row
    $(document).on("click", ".remove_item", function () {
        let row = $(this).closest(".item-row");
        let rowId = row.attr("id");

        // remove from our controls list
        category_controls = category_controls.filter(c => c.id !== rowId);

        row.remove();
    });

    // Run Estimate
    $("#run_estimate").on("click", function () {
        let items = [];
        $("#items_container .item-row").each(function () {
            let rowId = $(this).attr("id");
            let row = $(this);

            // find the matching control
            let ctrl = category_controls.find(c => c.id === rowId)?.control;
            let category_val = ctrl ? ctrl.get_value() : null;

            if (!category_val) {
                frappe.msgprint("Please select a category for all items before running estimate.");
                return; // skip this row
            }

            let item = {
                category: category_val,
                cif_value_usd: row.find(".cif").val(),
                volume_m3: row.find(".vol").val(),
                new_or_used: row.find(".condition").val()
            };

            items.push(item);
        });

        if (!items.length) {
            frappe.msgprint("Please add at least one item.");
            return;
        }

        $("#est_result").html("<p class='text-info'>⏳ Calculating estimates, please wait...</p>");

        let results = [];
        let total_duty = 0, total_service = 0, grand_total = 0;

        let promises = items.map(item =>
            frappe.call({
                method: "frappe.desk.query_report.run",
                args: {
                    report_name: "Shipping Estimator",
                    filters: item
                }
            }).then(r => {
                if (r.message && r.message.result && r.message.result.length) {
                    let data = r.message.result[0];
                    // Fetch the category title (async call)
            return frappe.db.get_doc("Common Item Category", item.category).then(cat => {
                results.push({ 
                    ...item, 
                    ...data, 
                    category_title: cat.category_name || cat.name 
                });
                total_duty += parseFloat(data.duty_amount || 0);
                total_service += parseFloat(data.service_fee || 0);
                grand_total += parseFloat(data.estimate_total || 0);
            });
                }
            }).catch(err => {
                console.error("Estimator API failed:", err);
                frappe.msgprint("Error fetching estimate. Please check category or HS Code setup.");
            })
        );

        Promise.all(promises).then(() => {
            if (!results.length) {
                $("#est_result").html("<p class='text-danger'>No results found.</p>");
                return;
            }

            let html = `<table class="table table-bordered mt-3">
                <thead class="table-light">
                    <tr>
                        <th>Category</th>
                        <th>HS Code</th>
                        <th>Duty</th>
                        <th>Service</th>
                        <th>Total</th>
                    </tr>
                </thead><tbody>`;

            results.forEach(r => {
                let currency = r.currency || "USD";
                html += `<tr>
                    <td>${r.category} - ${r.category_title}</td>
                    <td>${r.hs_code}</td>
                    <td>${currency} ${parseFloat(r.duty_amount).toFixed(2)}</td>
                    <td>${currency} ${parseFloat(r.service_fee).toFixed(2)}</td>
                    <td><b>${currency} ${parseFloat(r.estimate_total).toFixed(2)}</b></td>
                </tr>`;
            });

            let currency = results[0].currency || "USD";
            html += `<tr class="table-success fw-bold">
                <td colspan="2">TOTAL</td>
                <td>${currency} ${total_duty.toFixed(2)}</td>
                <td>${currency} ${total_service.toFixed(2)}</td>
                <td>${currency} ${grand_total.toFixed(2)}</td>
            </tr>`;
            html += "</tbody></table>";

            $("#est_result").html(html);
        });
    });
};
