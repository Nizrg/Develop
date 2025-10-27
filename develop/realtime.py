import frappe
import time

@frappe.whitelist()
def demo_progress():
    total = 5  # total steps
    for i in range(total):
        time.sleep(1)  # simulate work

        # Show progress in UI
        frappe.publish_progress(
            percent=((i + 1) / total) * 100,
            title="Demo Progress",
            description=f"Completed step {i+1} of {total}"
        )

    return "Done!"
