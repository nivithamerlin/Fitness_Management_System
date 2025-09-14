frappe.ui.form.on("Membership Plans", {
    plan_name: function(frm) {
        if (frm.doc.plan_name === "Basic") {
            frm.set_value("plan_description", "Basic - plan which is for 3 months");
            frm.set_value("fees", 3000);
        } 
        else if (frm.doc.plan_name === "Premium") {
            frm.set_value("plan_description", "Premium - plan is for 6 months");
            frm.set_value("fees", 20000);
        } 
        else if (frm.doc.plan_name === "Annual") {
            frm.set_value("plan_description", "Annual - plan is for one complete year");
            frm.set_value("fees", 25000);
        } 
        else {
            frm.set_value("plan_description", "");
            frm.set_value("fees", 0);
        }
    }
});
