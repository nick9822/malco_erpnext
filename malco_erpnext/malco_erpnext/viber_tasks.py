# -*- coding: utf-8 -*-

from __future__ import unicode_literals
import frappe, pytz
from urllib import error, request
import json

SET_WEBHOOK_ENDPOINT = "https://chatapi.viber.com/pa/set_webhook"
MESSAGE_ENDPOINT = "https://chatapi.viber.com/pa/post"
ACCOUNT_INFO = "https://chatapi.viber.com/pa/get_account_info"


@frappe.whitelist(allow_guest=True)
def webhook():
    return {"status": "OK"}


def register_webhook():
    api_key = frappe.get_doc("MalCo Keys", "").get_password("viber_group_api_key")
    data = {
        "url": "https://erp.malco.gr/api/method/malco_erpnext.malco_erpnext.viber_tasks.webhook",
        "auth_token": api_key,
    }
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    req = request.Request(SET_WEBHOOK_ENDPOINT, json.dumps(data).encode("utf-8"), headers)

    try:
        response = request.urlopen(req)
        result = response.read()

        print(response.getcode())
        print(result)

    except error.HTTPError as e:
        print("HTTP Error:", e.code)
        print(e.read())

    except error.URLError as e:
        print("URL Error:", e.reason)


def account_info():
    api_key = frappe.get_doc("MalCo Keys", "").get_password("viber_group_api_key")
    data = {
        "auth_token": api_key,
    }
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    req = request.Request(ACCOUNT_INFO, json.dumps(data).encode("utf-8"), headers)

    try:
        response = request.urlopen(req)
        result = response.read()

        print(response.getcode())
        print(result)

    except error.HTTPError as e:
        print("HTTP Error:", e.code)
        print(e.read())

    except error.URLError as e:
        print("URL Error:", e.reason)


@frappe.whitelist()
def send_error_logs():
    error_logs = frappe.get_list("Error Log", filters=[["sent_to_channel", "=", 0]])
    if len(error_logs) == 0:
        return

    api_key = frappe.get_doc("MalCo Keys", "").get_password("viber_group_api_key")

    for e in error_logs:
        error_log = frappe.get_doc("Error Log", e.name)

        utc = pytz.utc
        greek_tz = pytz.timezone("Europe/Athens")
        greek_date = utc.localize(error_log.creation).astimezone(greek_tz)

        text = "_*ERROR: {}*_\n{}\n{}\n{}\nPlease check error log at {}\n_*Timestamp: {}*_".format(
            error_log.method,
            "🔻🔻🔻",
            error_log.error,
            "🔺🔺🔺",
            "https://erp.malco.gr/desk#Form/Error%20Log/" + e.name,
            greek_date,
        )

        text = text[:6999]
        data = {
            "auth_token": api_key,
            "from": "rULv+QI7kvtt3T6J76cbWg==",
            "type": "text",
            "text": text,
        }
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        req = request.Request(MESSAGE_ENDPOINT, json.dumps(data).encode("utf-8"), headers)

        try:
            response = request.urlopen(req)
            result = response.read()

            print(response.getcode())
            print(result)

            error_log.sent_to_channel = 1
            error_log.save()

        except error.HTTPError as e:
            print("HTTP Error:", e.code)
            print(e.read())

        except error.URLError as e:
            print("URL Error:", e.reason)

    frappe.db.commit()
