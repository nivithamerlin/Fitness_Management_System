# Copyright (c) 2025, nivith and contributors
# For license information, please see license.txt
import frappe
from frappe.model.document import Document
from frappe.utils import today


class MembershipPlans(Document):
	def validate(self):
		if self.join_date > today():
			frappe.throw("Join date cannot be in the future")