frappe.query_reports["Shipper Summary"] = {
  filters: [
    {
      fieldname: "shipper",
      label: "Shipper",
      fieldtype: "Link",
      options: "Shipper",
      reqd: 1
    },
    {
      fieldname: "date_filter",
      label: "Date Filter",
      fieldtype: "Select",
      options: "Month to Date\nYear to Date\nCustom",
      default: "Month to Date"
    },
    {
      fieldname: "start_date",
      label: "Start Date",
      fieldtype: "Date"
    },
    {
      fieldname: "end_date",
      label: "End Date",
      fieldtype: "Date"
    }
  ],

  // Pre-set filters on load from route
  onload: function(report) {
    const today = frappe.datetime.get_today();

    // Handle preloaded filter values via frappe.route_options
    if (!frappe.query_report.get_filter_value("start_date") && 
        frappe.query_report.get_filter_value("date_filter") === "Month to Date") {
      frappe.query_report.set_filter_value("start_date", frappe.datetime.month_start(today));
      frappe.query_report.set_filter_value("end_date", today);
    }
    frappe.set_route("query-report", "Shipper Summary");

    // Cleanup route options so they don't persist
    frappe.route_options = null;
  },

  // Auto-adjust date fields when filter changes
  on_change: function(filters) {
    const today = frappe.datetime.get_today();
    const filter_type = frappe.query_report.get_filter_value("date_filter");

    if (filter_type === "Month to Date") {
      frappe.query_report.set_filter_value("start_date", frappe.datetime.month_start(today));
      frappe.query_report.set_filter_value("end_date", today);
    } else if (filter_type === "Year to Date") {
      frappe.query_report.set_filter_value("start_date", frappe.datetime.year_start(today));
      frappe.query_report.set_filter_value("end_date", today);
    } else {
      frappe.query_report.set_filter_value("start_date", null);
      frappe.query_report.set_filter_value("end_date", null);
    }
  }
};
