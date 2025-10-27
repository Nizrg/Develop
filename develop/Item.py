# import frappe
# @frappe.whitelist()
# def set_serial_number_series(item_code,item_group):
    
#     if item_code and item_group:
#         print("4444444444444444", item_code, item_group)
#         series_pattern = f"{item_code[:2].upper()}-{item_group[:2].upper()}-.#####"
        
#         # frappe.db.set_value("Item", name, "serial_no_series", series_pattern)
#         return series_pattern   