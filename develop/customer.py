import frappe
import re    


def on_customer_insert(doc, method):
    if doc.customer_group:
        count = frappe.db.count("Customer", {"customer_group": doc.customer_group})
        doc.db_set("custom_customer_group_count", count, update_modified=False)

def on_customer_trash(doc, method):
    if doc.customer_group:
        updated_count = frappe.db.count("Customer", {"customer_group": doc.customer_group})
        frappe.db.set_value("Customer", doc.customer_group, "custom_customer_group_count", updated_count)

def validate_custom_unique_code(doc, method):
    if doc.custom_unique_code:
        existing = frappe.db.exists("Customer", {
            "custom_unique_code": doc.custom_unique_code,
            "name": ["!=", doc.name]
        })
        if existing:
            frappe.throw(f"Unique Code '{doc.custom_unique_code}' is already assigned to another customer.")

def show_popup(doc, method):
    if doc.primary_address:
        frappe.msgprint("Customer details updated. Primary Address selected.")