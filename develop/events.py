import frappe

def before_save(self, method):
    
    if self.max_marks and self.total_marks is not None:
        self.percentage = (self.total_marks / self.max_marks) * 100
        
    else:
        self.percentage = 0
            