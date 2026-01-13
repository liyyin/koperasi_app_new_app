import frappe

def get_context(context):
    context.title = "Daftar Anggota"
    context.today = frappe.utils.today()