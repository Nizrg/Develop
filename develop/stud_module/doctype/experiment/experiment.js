// Copyright (c) 2025, user and contributors
// For license information, please see license.txt

//  frappe.ui.form.on("experiment", {
//  	setup(frm) {
//        frappe.msgprint("msg from setup");
//  	},
//     before_load(frm){
//      frappe.msgprint("msg from before load");
//     },
//     onload(frm){
//       frappe.msgprint("msg from onload");
//     },
//     refresh(frm){
//       frappe.msgprint("msg from refresh");
//     },
//     onload_post_render(frm){
//        frappe.msgprint("msg from onload_post_render");
//     },
//     validate(frm){
//        frappe.msgprint("msg from validate");
//     },
//     before_save(frm){
//        frappe.msgprint("msg from before save");    
//     },
//     after_save(frm){
//        frappe.msgprint("msg from after save");
//     },
//     before_submit(frm){
//        frappe.msgprint("msg from before submit");
//     },
//     on_submit(frm){
//        frappe.msgprint("msg from on submit");
//     },
//     before_cancel(frm){
//       frappe.msgprint("msg from before cancel");
//     },
//     after_cancel(frm){
//        frappe.msgprint("msg from after cancel");
//     },
//     before_discard(frm){
//        frappe.msgprint("msg from before discard");
//     },
//     after_discard(frm){
//        frappe.msgprint("msg from after discard");
//     },
//     timeline_refresh(frm){
//        frappe.msgprint("msg from timeline refresh");
//     }
    
// });

frappe.ui.form.on('experiment', {
    before_child_remove: function(frm, cdt, cdn) {
      frappe.msgprint('A row is about to be removed from child_table.');
    },

    child_add: function(frm, cdt, cdn) {
       frappe.msgprint('A new row was added to child_table.');
    },

    child_remove: function(frm, cdt, cdn) {
       frappe.msgprint('A row was removed from child_table.');
    },

    child_move: function(frm, cdt, cdn) {
       frappe.msgprint('A row in child_table was moved.');
    }
});
