import frappe
from erpnext.buying.doctype.purchase_order.purchase_order import PurchaseOrder

class CustomPurchaseOrder(PurchaseOrder):
    def validate(self):
        # Keep the original validations
        super().validate()

        # Add custom validation
        if not self.custom_expected_delivery_date:
            frappe.throw("Expected Delivery Date is mandatory. Please set it before saving.")
