import frappe
from frappe.utils import today, add_days, nowdate
def send_daily_renewal_reminders():
    expiring_membership = frappe.get_all(
        "Membership Plans",
        filters={
            "status": "Active",
            "join_date": ["between", [today(), add_days(today(), 7)]]
        },
        fields=["member_id", "plan_name", "join_date"]
    )
    if not expiring_membership:
        return
    for membership in expiring_membership:
        frappe.sendmail(
            recipients=["nivithamerlin@gmail.com"],
            subject="Membership Renewal Reminder",
            message=(
                f"Dear Member {membership.member_id},<br>"
                f"Your {membership.plan_name} plan is about to expire on {membership.join_date}.<br>"
                "Please renew your membership to continue." 

            )
        )
def send_weekly_expired_summary():
    expired = frappe.get_all(
        "Membership Plans",
        filters={"status": "Expired"},
        fields=["member_id", "plan_name", "join_date"]
    )
    if not expired:
        return
    message = "<h3>Weekly Summary - Expired Memberships</h3><table border='1' cellspacing='0' cellpadding='5'>"
    message += "<tr><th>Membership ID</th><th>Plan name</th><th>Join Date</th></tr>"
    for membership in expired:
        message += f"<tr><td>{membership.member_id}</td><td>{membership.plan_name}</td><td>{membership.join_date}</td></tr>"
    message += "</table>"
    frappe.sendmail(
        recipients=["nivithamerlin@gmail.com"],
        subject="Weekly Membership Expired Summary",
        message=message
    )