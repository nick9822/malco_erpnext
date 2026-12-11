import frappe
from frappe.desk.form.load import get_attachments

def get_context(context):
    if frappe.session.user == "Guest":
        raise frappe.PermissionError
    context.file_list = get_portal_files("Project", frappe.form_dict.project)
    context.no_cache = 1
    context.show_sidebar = False

@frappe.whitelist(allow_guest=True)
def get_projects_hc():
    if frappe.session.user == "Guest":
        raise frappe.PermissionError
    qualified_order_list = []
    for project in frappe.db.get_list("Project"):
        checklist = frappe.db.get_list("Project User", filters={"parent": project.name, "user": frappe.session.user}, fields=["name", "parent"], limit_page_length=100)
        if checklist:
            qualified_order_list.append(frappe.db.get("Project", project.name))
    return qualified_order_list

@frappe.whitelist(allow_guest=True)
def get_projects_lc():
    if frappe.session.user == "Guest":
        raise frappe.PermissionError
    return [frappe.get_doc("Project", item.parent) for item in frappe.db.get_list("Project User", filters={"user": frappe.session.user}, fields=["name", "parent"])]

@frappe.whitelist(allow_guest=True)
def get_projects():
    if frappe.session.user == "Guest":
        raise frappe.PermissionError
    return frappe.db.sql("""select distinct project.project_name, project.customs_document_type, project.status, project.eta_or_etd, project.date_of_final_delivery_or_dispatch, project.house_master, project.country_of_import_or_export, project.country_of_final_destination, project.master_bol_or_cmr, cntd.container_number, cntd.lot_number, project.external_means_of_transport from tabProject as project left join `tabProject User` as project_user on project_user.parent = project.name left join `tabContainer data` as cntd on cntd.parent = project.name where project_user.user = %(user)s and (project.container = 0 or cntd.idx = 1) order by project.date_of_final_delivery_or_dispatch desc""", {"user": frappe.session.user}, as_dict=True)

def get_portal_files(doctype, name):
    return [{"filename": item.file_name, "filepath": item.file_url} for item in get_attachments(doctype, name) if item.is_private != 1]
