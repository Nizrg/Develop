import frappe
from erpnext.accounts.doctype.sales_invoice.sales_invoice import make_delivery_note as original_make_delivery_note

@frappe.whitelist()
def make_delivery_note(source_name, target_doc=None):
    delivery_note = original_make_delivery_note(source_name, target_doc)

    if not delivery_note.get("custom_special_note"):
        delivery_note.custom_special_note = "Thank you for your business!"

    return delivery_note
