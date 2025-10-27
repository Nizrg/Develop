import frappe
from frappe.utils import nowdate, add_days

def update_inactive_students():
    inactive_since = add_days(nowdate(), -20)

    students = frappe.get_all("Student", filters={
        "status": "Active",
        "enrollment_date": ("<", inactive_since)
    }, pluck="name")

    for student in students:
        doc = frappe.get_doc("Student", student)
        doc.status = "Inactive"
        doc.save()
    frappe.db.commit()
