# Copyright (c) 2025, user and contributors
# For license information, please see license.txt
import frappe
from frappe.model.document import Document


class CustomerFeedback(Document):
    def on_submit(self):
        subject = "Thank You for Your Feedback!"
        message = f"""
        <p>Dear {self.customer_name},</p>
        <p>Thank you for your feedback:</p>
        <blockquote>{self.feedback}</blockquote>
        <p>We appreciate your time.</p>
        <p>Regards,<br>Support Team</p>
        """
        
        if self.customer_email:
            frappe.sendmail(
                recipients=[self.customer_email],
                subject=subject,
                message=message,
                delayed=False,
                reference_doctype=self.doctype,
                reference_name=self.name
            )
