// Copyright (c) 2025, user and contributors
// For license information, please see license.txt

frappe.query_reports["Student Summary"] = {
    filters: [
        {
            fieldname: "grade",
            label: "Grade",
            fieldtype: "Select",
            options:grade,
            default: ""
        }
    ]
};