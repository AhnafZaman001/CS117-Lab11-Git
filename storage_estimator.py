# CS-117 Lab 10 - Digital File Storage & Transfer Estimator
# Author: Muhammad Ahnaf (CMS 590228, BSCS-16 Section C)

# input() returns text, so numbers are converted with int()/float()
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

total_mb = file_count * average_size_mb
total_gb = total_mb / 1024                 # 1 GB = 1024 MB

# Speed is in megabits per second but size is in megabytes, so multiply by 8
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
