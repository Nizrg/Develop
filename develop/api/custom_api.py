import frappe
import json

@frappe.whitelist(allow_guest=True)
def create_student(data: dict):
    """
    Create Student with subject child table details.
    Example JSON:
    {
        "student_id": "STU-001",
        "student_name": "John Doe",
        "date_of_birth": "2005-01-10",
        "gender": "Male",
        "grade": "A",
        "enrollment_date": "2023-06-15",
        "status": "Pass",
        "total_marks": 450,
        "max_marks": 500,
        "percentage": 90,
        "employee_id": "EMP-0001",
        "subjects": [
            {"sub_name": "Math", "stud_marks": 95, "stud_max_marks": 100},
            {"sub_name": "Science", "stud_marks": 88, "stud_max_marks": 100}
        ]
    }
    """

    if isinstance(data, str):
        data = json.loads(data)

    # Create parent Student document
    student_doc = frappe.get_doc({
        "doctype": "Student",
        "student_id": data.get("student_id"),
        "student_name": data.get("student_name"),
        "date_of_birth": data.get("date_of_birth"),
        "gender": data.get("gender"),
        "grade": data.get("grade"),
        "enrollment_date": data.get("enrollment_date"),
        "status": data.get("status"),
        "total_marks": data.get("total_marks"),
        "max_marks": data.get("max_marks"),
        "percentage": data.get("percentage"),
        "employee_id": data.get("employee_id")
    })

    # Add child table rows (subject table)
    for sub in data.get("subjects", []):
        student_doc.append("subject", {
            "sub_name": sub.get("sub_name"),
            "stud_marks": sub.get("stud_marks"),
            "stud_max_marks": sub.get("stud_max_marks")
        })

    # Save Student record
    student_doc.insert(ignore_permissions=True)
    frappe.db.commit()

    return {"status": "success", "student_id": student_doc.name}
