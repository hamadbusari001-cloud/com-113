#student payment receipt program
# student name: hamad busari
# student_id: ACT260007

name = "hamad busari" 
student_id= "ACT260007"

#student fee details
acceptance_fee = 25000
school_fees = 150000 

# Calculate total money paid
total_paid = acceptance_fee + school_fees

# Display student payment receipt

print("\n--- Student Payment Receipt ---")
print("Name:", name)
print("Student ID:", student_id)
print("Acceptance Fee: NGN", format(acceptance_fee, ",.2f"))
print("School Fees NGN", format(school_fees, ",.2f"))
print("---------------------------------------")
print("Total Paid NGN", format(total_paid, ",.2f"))