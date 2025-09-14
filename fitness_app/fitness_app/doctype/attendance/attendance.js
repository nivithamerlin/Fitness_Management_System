frappe.ui.form.on("Attendance", {
    validate: function(frm) {
        if (frm.doc.member_id && frm.doc.date) {
            frappe.call({
                method: "frappe.client.get_list",
                args: {
                    doctype: "Attendance",
                    filters: {
                        member_id: frm.doc.member_id,
                        date: frm.doc.date
                    },
                    fields: ["name"]
                },
                callback: function(r) {
                    if (r.message && r.message.length > 0 && r.message[0].name !== frm.doc.name) {
                        frappe.throw("Attendance already exists for this member on the selected date.");
                    }
                }
            });
        }
    }
});
