import frappe

def test_db_api():
    # Insert a record
    frappe.db.sql("""
        INSERT INTO `tabBook` (name, title, author)
        VALUES (%s, %s, %s)
    """, ("BOOK-TEST", "Book 1", "Author A"))
    
    frappe.db.commit()
    print("Inserted BOOK-TEST")

    title = frapppe.db.get_value("Book", "BOOK-TEST", "title")
    print("Fetched Title:", title)

    
    books = frappe.db.get_all("Book", fields=["name", "title"])
    print("All Books:", books)

    # Count
    count = frappe.db.count("Book")
    print("Book Count:", count)

    # Update
    frappe.db.set_value("Book", "BOOK-TEST", "author", "Changed Author")
    print("Author updated")

    # Delete
    frappe.db.delete("Book", {"name": "BOOK-TEST"})
    print("Deleted BOOK-TEST")
    
    books = frappe.db.get_list('Book')
    print(books)
    return books

