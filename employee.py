import sys

name = sys.argv[1]
working_days = int(sys.argv[2])
attended_days = int(sys.argv[3])

percentage = (attended_days / working_days) * 100

if percentage >= 75:
    status = "Eligible"
else:
    status = "Not Eligible"

print("Employee Name:", name)
print("Attendance Percentage:", percentage)
print("Status:", status)
