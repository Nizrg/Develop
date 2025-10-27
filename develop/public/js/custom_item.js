// frappe.ui.form.on('Item',{
//     "has_serial_no" : function(frm){
//         frm.set_value('serial_no_series','');
        
//         if (frm.doc.has_serial_no){
//             frappe.call({
//                 method: "develop.Item.set_serial_number_series",
//                 args: {
//                     item_code: frm.doc.item_code,   
//                     item_group: frm.doc.item_group,
//                 },
//                 callback: function(r) {
//                     if (r.message) {
//                         frm.set_value("serial_no_series",r.message);
//                     }
//                 }
//             });
//         }
//     }
// });