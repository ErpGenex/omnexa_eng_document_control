# Copyright (c) 2026, ErpGenEx
# Auto-generated Global Excellence report pack

import frappe
from frappe import _


def execute(filters=None):
	data = frappe.db.sql(
		"""
		SELECT `name`, `document_title`, `document_number`, `vertical`, `registration_status`, `company`
		FROM `tabOmnexa Document Register`
		ORDER BY modified DESC
		LIMIT 500
		""",
		as_dict=True,
	)
	columns = [
		{"label": _("Name"), "fieldname": "name", "fieldtype": "Link", "width": 140},
		{"label": _("Document Title"), "fieldname": "document_title", "fieldtype": "Data", "width": 120},
		{"label": _("Document Number"), "fieldname": "document_number", "fieldtype": "Data", "width": 120},
		{"label": _("Vertical"), "fieldname": "vertical", "fieldtype": "Select", "width": 120},
		{"label": _("Status"), "fieldname": "registration_status", "fieldtype": "Select", "width": 120},
		{"label": _("Company"), "fieldname": "company", "fieldtype": "Link", "width": 120}
	]
	return columns, data
