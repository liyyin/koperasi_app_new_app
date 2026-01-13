import frappe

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

@frappe.whitelist(allow_guest=True)
def get_kop_ang_by_id(name):
    result = frappe.get_all(
        "Kop_ang",
        filters={"name": ["like", f"%{name}%"]},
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
