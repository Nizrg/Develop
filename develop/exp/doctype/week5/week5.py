# # Copyright (c) 2025, user and contributors
# # For license information, please see license.txt
# import frappe
# from frappe.model.document import Document

# class week5(Document):
# 	def validate(self):
# 		#frappe.get_doc
# 		user_doc = frappe.get_doc("User", "Administrator")
# 		frappe.msgprint(f"Full Name of Administrator: {user_doc.full_name}")

# 		last_user = frappe.get_last_doc("User")
# 		frappe.msgprint(f"Last created User: {last_user.full_name}")

# 		#frappe.new_doc
#         new_doc = frappe.new_doc("week5")

#         new_doc.title = "Created from Code"

#         new_doc.insert()
#         frappe.msgprint(f"New Week5 record created: {new_doc.name}")

# 		#Delete doc
# 		frappe.delete_doc("week5","5insbj2o3d")
# 		frappe.msgprint("week5 record 5insbj2o3d has been deleted.")

# 		#Save again (after editing)
# 		new_doc.title = "Updated Title"
# 		new_doc.save()

# 		#Rename it
# 		renamed_docname = frappe.rename_doc("week5", new_doc.name, "RENAMED")

# 		#Reload the renamed doc
# 		doc = frappe.get_doc("week5", RENAMED)
# 		doc.reload()

# 		#Check if a value changed
# 		changed = doc.has_value_changed("title")
# 		frappe.msgprint(f"Has title changed? {changed}")

# 		#Get doc before save (to compare state)
# 		old = doc.get_doc_before_save()
# 		if old:
# 			frappe.msgprint(f"Before Save: Title was {old.title}")

# 		#Check permission
# 		has_perm = doc.check_permission("read")
# 		frappe.msgprint(f"Has read permission: {has_perm}")

# 		#Get title (for display)
# 		title = doc.get_title()
# 		frappe.msgprint(f"Doc title: {title}")

# 		#Notify the system (realtime events, etc.)
# 		doc.notify_update()

# 		#Add a comment
# 		doc.add_comment("Comment", "This is a test comment.")

# 		#Add "seen" and "viewed"
# 		doc.add_seen("Administrator")
# 		doc.add_viewed("Administrator")

# 		#Add a tag
# 		doc.add_tag("test-tag")

# 		#Get all tags
# 		tags = doc.get_tags()
# 		frappe.msgprint(f"Tags: {tags}")

# 		#Finally, delete the doc
# 		doc.delete()
# 		frappe.msgprint(f"Temp week5 doc {renamed_docname} deleted.")
  
  
# frappe.db.get_list('week5')