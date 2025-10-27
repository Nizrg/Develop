# Copyright (c) 2025, Your Name and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    columns = [
        {"label": "Student ID", "fieldname": "student_id", "fieldtype": "Data", "width": 120},
        {"label": "Student Name", "fieldname": "student_name", "fieldtype": "Data", "width": 150},
        {"label": "Grade", "fieldname": "grade", "fieldtype": "Select", "width": 100},
        {"label": "Total Marks", "fieldname": "total_marks", "fieldtype": "Float", "width": 120},
        {"label": "Status", "fieldname": "status", "fieldtype": "Select", "width": 100},
    ]

    data = frappe.get_all("Student",
        fields=["student_id", "student_name", "grade", "total_marks", "status"],
        order_by="student_name asc"
    )

    return columns, data
