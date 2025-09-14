# Copyright (c) 2025, nivith and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import get_datetime, time_diff_in_hours

class Attendance(Document):
	def validate(self):
		if self.check_in and self.check_out:
			in_time = get_datetime(self.check_in)
			out_time = get_datetime(self.check_out)
			if out_time < in_time:
				frappe.throw("Check-out time cannot be earlier than check-in time")
			self.duration = time_diff_in_hours(out_time, in_time)