import frappe

def fix_customer_group_sequence():
    # Fetch all customers sorted by customer_group_count
    customers = frappe.get_all("Customer", fields=["name", "custom_customer_group_count"], order_by="custom_customer_group_count asc")
    
    expected_id = 1
    for cust in customers:
        if cust.custom_customer_group_count != expected_id:
            frappe.db.set_value("Customer", cust.name, "custom_customer_group_count", expected_id)
        expected_id += 1

    frappe.db.commit()
    
# import frappe
# from frappe import _
# from erpnext.stock.doctype.item.item import Item

# class CustomItem(Item):
#     def validate_attributes(self):
#         existing_variant = frappe.db.get_value("Item", {
#             "variant_of": self.variant_of,
#             "name": ["!=", self.name]
#         }, "name")

#         if existing_variant:
#             link = frappe.utils.get_link_to_form("Item", existing_variant)
#             frappe.throw(_(" Duplicate Variant Detected! This combination already exists → {0}").format(link))