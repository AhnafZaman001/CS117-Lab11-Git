# CS-117 Lab 10 - Digital File Storage & Transfer Estimator
# Author: Muhammad Ahnaf (CMS 590228, BSCS-16 Section C)

# input() returns text, so numbers are converted with int()/float()
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps (1 Mbps = 1000 kbps): "))
number_of_backup_copies = int(input("Enter number of backup copies: "))

total_mb = file_count * average_size_mb
total_gb = total_mb / 1024                 # 1 GB = 1024 MB

# Storage for several copies: one multiplication, no if/loops needed
backup_total_mb = total_mb * number_of_backup_copies
backup_total_gb = backup_total_mb / 1024

# Speed is in megabits per second but size is in megabytes, so multiply by 8
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# Results are rounded to 2 decimal places so they are easier to read
print("----- Storage & Transfer Estimate -----")
print("Student:", student_name)
print("Total storage (MB):", round(total_mb, 2))
print("Approx. total storage (GB):", round(total_gb, 2))
print("Storage for", number_of_backup_copies, "copies (MB):", round(backup_total_mb, 2))
print("Storage for", number_of_backup_copies, "copies (GB):", round(backup_total_gb, 2))
print("Ideal transfer time (seconds):", round(transfer_seconds, 2))
print("Ideal transfer time (minutes):", round(transfer_minutes, 2))
