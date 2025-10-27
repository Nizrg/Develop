app_name = "develop"
app_title = "Develop"
app_publisher = "user"
app_description = "develop"
app_email = "use@123"
app_license = "mit"


doc_events = {
    "Customer": {
        "onload": "develop.customer.on_customer_insert",
        "on_trash": "develop.customer.on_customer_trash",
        "validate": "develop.customer.validate_custom_unique_code",
        "on_update": "develop.customer.show_popup"  
    },
    "Student": {
        "before_save": "develop.events.before_save",
        # "validate": "develop.database_api_test.student_db_operations"
    },
    # "Item": {
    #     "after_insert" : "develop.Item.set_serial_number_series",
    # }
}   
doctype_js = {
    "Customer": "/public/js/custom_customer.js",
    # "Item": "/public/js/custom_item.js",
    # "Student": "/public/js/student_custom_button.js",
}

fixtures = [
    "Student", #exports all the records from student table
    {"dt":"Student", "filters": [["stud_name"]]}, #to export specific student name from the student table
]   

scheduler_events = {
    "daily": [
        "develop.stud_module.doctype.student.student_utils.update_inactive_students"
        ],
    "hourly": [
            "develop.tasks.fix_customer_group_sequence"
        ]
}

override_doctype_class = {
    "Purchase Order": "develop.override.purchase_order.CustomPurchaseOrder"
#     "Item": "develop.tasks.CustomItem"
}

override_whitelisted_methods = {
    "erpnext.accounts.doctype.sales_invoice.sales_invoice.make_delivery_note": "develop.api.make_delivery_note"
}

after_migrate = ["develop.custom_task.override_item_methods"]


test_string = "value"
test_list = ["value"]
test_dict = {
    "key": "value"
}

doctype_list_js = {
    "Student": "public/js/student_list.js",
    "Customer": "public/js/custom_button_customer.js"
}
# app_include_js = ["/assets/develop/public/js/custom_item.js"]
# app_include_js = ["/assets/develop/js/Custom_desk.js"]
# app_include_css = ["/assets/develop/css/Custom_desk.css"]

# web_include_js = ["/assets/develop/js/portal.js"]
# web_include_css = ["/assets/develop/css/portal.css"]

before_install = "develop.setup.install.before_install"
after_install = "develop.setup.install.after_install"
after_sync = "develop.setup.install.after_sync"


# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "develop",
# 		"logo": "/assets/develop/logo.png",
# 		"title": "Develop",
# 		"route": "/develop",
# 		"has_permission": "develop.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/develop/css/develop.css"
# app_include_js = "/assets/develop/js/develop.js"

# include js, css files in header of web template
# web_include_css = "/assets/develop/css/develop.css"
# web_include_js = "/assets/develop/js/develop.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "develop/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "develop/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "develop.utils.jinja_methods",
# 	"filters": "develop.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "develop.install.before_install"
# after_install = "develop.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "develop.uninstall.before_uninstall"
# after_uninstall = "develop.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "develop.utils.before_app_install"
# after_app_install = "develop.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "develop.utils.before_app_uninstall"
# after_app_uninstall = "develop.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "develop.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"develop.tasks.all"
# 	],
# 	"daily": [
# 		"develop.tasks.daily"
# 	],
# 	"hourly": [
# 		"develop.tasks.hourly"
# 	],
# 	"weekly": [
# 		"develop.tasks.weekly"
# 	],
# 	"monthly": [
# 		"develop.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "develop.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "develop.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "develop.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["develop.utils.before_request"]
# after_request = ["develop.utils.after_request"]

# Job Events
# ----------
# before_job = ["develop.utils.before_job"]
# after_job = ["develop.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"develop.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }
