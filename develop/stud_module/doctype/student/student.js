// Copyright (c) 2025, user and contributors
// For license information, please see license.txt

frappe.ui.form.on('Student', {
    refresh: function(frm) {
        console.log('helloooooo',frm.doc.name)
        if(frm.doc.name && !frm.doc.employee_id) {
            console.log('11111111',frm.doc.name)

                frm.add_custom_button(__('Create Employee'), function() {
            
                    frappe.call({
                        method: "develop.stud_module.doctype.student.student.create_employee",
                        args: {
                            first_name : frm.doc.student_name,
                            date_of_joining : frappe.datetime.now_date(),
                            gender : frm.doc.gender,
                            date_of_birth : frm.doc.date_of_birth,
                            student_id: frm.doc.name,
                            custom_student_id: frm.doc.employee_id


                        },
                        callback: function(r){
                            if(!r.exc) {
                                frappe.msgprint('Employee created successfully', [r.message]);
                                frm.reload_doc();
                            }
                        } 
                    })
                }, __("Create Employee"));
        }   
    },
    validate: function(frm) {
        for (let row of frm.doc.subject) {
            if (row.marks < 0) {
                frappe.throw("Marks cannot be negative");
            }
        }
    },
    gender: function(frm){
        console.log("error")
    }
});