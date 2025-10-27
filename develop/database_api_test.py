import frappe

def student_db_operations(doc, method):
    frappe.msgprint("helooooooooooo")
    # 1. Get total count of students
    student_count = frappe.db.count('Student')
    print('student_count')
    # 2. Get list of students with 'Excellent' status
    excellent_students = frappe.db.get_list('Student', filters={'status': 'Excellent'}, fields=['name', 'student_name'])

    # 3. Get a student's name with a filter
    first_passed = frappe.db.get_value('Student', {'status': 'Pass'}, 'student_name')

# Replace student_email with student_name or another existing field
    exists = frappe.db.exists('Student', {'student_name': 'Demo student'})

# Replace student_email with student_name or another existing field
    # doc.db_set("status", f"Total Students: {student_count}") 