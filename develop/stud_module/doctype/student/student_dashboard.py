import frappe
from frappe import _

def get_data():
    return{
        "fieldname" : 'custom_student_id',
        "non_standard_fieldnames": {
            "Linked DocType 1": "employee",
        },
        "transactions" : [
            {
                "label" : _("Employee"),
                "items": ["Employee"],
            },
        ],        
    }