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

@frappe.whitelist(allow_guest=True)
def create_kop_ang(nama, nik, tanggal, status=None, simpanan=None):
    import json
    
    data = {
        "doctype": "Kop_ang",
        "nama": nama,
        "nik": nik,
        "tanggal": tanggal,
        "status": status
    }
    
    doc = frappe.get_doc(data)
    
    if simpanan:
        if isinstance(simpanan, str):
            simpanan = json.loads(simpanan)
        
        for item in simpanan:
            doc.append("simpanan", item)
    
    doc.insert(ignore_permissions=True)
    return doc

@frappe.whitelist(allow_guest=True, methods=["PUT", "PATCH"])
def update_kop_ang(name, status=None, tanggal=None):
    doc = frappe.get_doc("Kop_ang", name)
    if status:
        doc.status = status
    if tanggal:
        doc.tanggal = tanggal
    doc.save(ignore_permissions=True)
    return doc

@frappe.whitelist(allow_guest=True)
def add_simpanan(kop_ang, type_simpanan, jumlah):
    doc = frappe.get_doc("Kop_ang", kop_ang)
    doc.append("simpanan", {
        "type_simpanan": type_simpanan,
        "jumlah": jumlah
    })
    doc.save(ignore_permissions=True)
    return doc
