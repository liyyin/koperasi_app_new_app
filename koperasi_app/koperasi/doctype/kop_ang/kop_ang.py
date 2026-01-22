# Copyright (c) 2026, Liyyin and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Kop_ang(Document):
	pass


@frappe.whitelist(allow_guest=True)
def list_kop_ang():
    result = frappe.get_all(
        "Kop_ang",
        fields=["name", "nama", "nik", "tanggal", "status"],
        order_by="creation desc",
        ignore_permissions=True
    )

    for d in result:
        d.simpanan = frappe.get_all(
            "simpanan_pkpk",
            filters={"parent": d.name},
            fields=["type_simpanan", "jumlah", "modiefied_date"],
            ignore_permissions=True
        )

    return result