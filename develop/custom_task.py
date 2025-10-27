import frappe
from frappe import _
from erpnext.stock.doctype.item.item import Item

def override_item_methods():
    
    def custom_validate_attributes(self):
        # Original logic + custom error message
        existing_variant = frappe.db.get_value("Item", {
            "variant_of": self.variant_of,
            "name": ["!=", self.name]
        }, "name")

        if existing_variant:
            link = frappe.utils.get_link_to_form("Item", existing_variant)
            frappe.throw(_("🚫 Variant Already Exists! Please check").format(link))

    # Replace the original method with custom one
    Item.validate_attributes = custom_validate_attributes
