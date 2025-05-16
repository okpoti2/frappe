frappe.provide("erpnext.freight.dashboard_chart");

frappe.pages['freight-dashboard'].on_page_load = function(wrapper) {
    frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Freight Dashboard',
        single_column: true
    });

    new erpnext.freight.dashboard_chart.ShipperWiseConsignment(wrapper);
};

erpnext.freight.dashboard_chart.ShipperWiseConsignment = class {
    constructor(wrapper) {
        this.wrapper = $(wrapper);
        this.page = wrapper.page;
        this.init();
    }

    init() {
        this.render_chart();
    }

    render_chart() {
        frappe.call({
            method: "erpnext.freight.report.consignment_trends.consignment_trends.execute",
            args: {
                filters: {
                    period: "Monthly",
                    based_on: "Shipper"
                }
            },
            callback: (r) => {
                if (r.message) {
                    const { columns, data } = r.message;

                    const labels = data.map(row => row.shipper);
                    const values = data.map(row => row.total_consignments);

                    this.chart = new frappe.Chart(this.wrapper.find('.page-content'), {
                        title: "Shipper Wise Consignment",
                        data: {
                            labels: labels,
                            datasets: [
                                {
                                    name: "Consignments",
                                    values: values
                                }
                            ]
                        },
                        type: 'bar',
                        height: 300,
                        colors: ['#7cd6fd']
                    });
                }
            }
        });
    }
};