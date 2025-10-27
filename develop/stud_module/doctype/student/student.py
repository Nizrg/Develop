# Copyright (c) 2025, user and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import today

@frappe.whitelist()
def create_employee(first_name, date_of_joining, gender, date_of_birth, student_id, custom_student_id):
    print('heloo', first_name, gender, date_of_birth, date_of_joining)
    employee = frappe.new_doc('Employee')
    employee.first_name=first_name  
    employee.gender=gender
    employee.date_of_birth=date_of_birth
    employee.date_of_joining=frappe.utils.today()
    employee.custom_student_id=name
    employee.insert()
    
    frappe.db.set_value('Student', student_id, 'employee_id', employee.name)
    return employee.name


class Student(Document):
    def validate(self):
        total_marks = 0
        total_max = 0

        for row in self.get('subject'):
            total_marks += row.stud_marks
            total_max += row.stud_max_marks 
        
        self.total_marks = total_marks
        self.max_marks = total_max

        if total_max > 0:
            self.percentage = (total_marks / total_max) * 100
        else:
            self.percentage = 0

        if self.percentage < 33:
            self.status = "Fail"
        elif self.percentage <= 50:
            self.status = "Pass"
        else:
            self.status = "Excellent"