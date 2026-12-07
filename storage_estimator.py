# CS-117 Lab 12 - Digital Storage Batch Analyzer (step 1: decisions)

number_of_files = int(input("Number of files: "))
average_mb = float(input("Average file size (MB): "))
available_gb = float(input("Available storage (GB): "))
speed_mbps = float(input("Transfer speed (Mbps): "))

total_mb = number_of_files * average_mb
total_gb = total_mb / 1024
transfer_seconds = (total_mb * 8) / speed_mbps

if total_gb <= available_gb:
    print("Storage result: FITS")
    print("Remaining GB:", round(available_gb - total_gb, 2))
else:
    print("Storage result: DOES NOT FIT")
    print("Shortfall GB:", round(total_gb - available_gb, 2))

if transfer_seconds < 60:
    print("Transfer category: short")
elif transfer_seconds <= 600:
    print("Transfer category: moderate")
else:
    print("Transfer category: long")
