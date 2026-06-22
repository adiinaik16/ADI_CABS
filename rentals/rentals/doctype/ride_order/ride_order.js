// Copyright (c) 2026, XYZ and contributors
// For license information, please see license.txt

frappe.ui.form.on("Ride Order", {
	refresh(frm) {
        if(frm.doc.status === "New"){

            frm.add_custom_button("Accept" , () => {
                // status
                frm.set_value("status" , "Accepted")
                // save
                frm.save()
            }, "Actions")

            frm.add_custom_button("Reject" , () => {
                // status
                frm.set_value("status" , "Rejected")
                // save
                frm.save()
            }, "Actions")
        }
	},
});

frappe.ui.form.on("Ride Order", {
	refresh(frm) {
        
	},
    rate(frm){
        // recalculate
        frm.trigger("update_total_amount")
    },

    update_total_amount(frm){
        total_d = 0
        for (let item of frm.doc.items){
            total_d += item.distance
        }
        const amount = total_d * frm.doc.rate
        frm.set_value("total_amount",amount)
    }
});

frappe.ui.form.on('Ride Booking Item', {
	refresh(frm) {
		// your code here
	},
    distance(frm,cdt,cdn){
       frm.trigger("update_total_amount")
    },
    items_remove(frm){
        frm.trigger("update_total_amount")
    }
})
