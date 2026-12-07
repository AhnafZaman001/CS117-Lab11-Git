# CS-117 Lab 12 - Digital Storage Batch Analyzer
# Muhammad Ahnaf | CMS 590228 | BSCS-16 Section C
# Extends the Lab 10 estimator: validates input, loops over files,
# decides whether they fit, and classifies the transfer time.

# ---------- Validated inputs (0 or negative values are re-asked) ----------
number_of_files = int(input("Number of files: "))
while number_of_files <= 0:
    print("Number of files must be greater than zero.")
    number_of_files = int(input("Number of files: "))

available_gb = float(input("Available storage (GB): "))
while available_gb <= 0:
    print("Available storage must be positive.")
    available_gb = float(input("Available storage (GB): "))

speed_mbps = float(input("Transfer speed (Mbps): "))
while speed_mbps <= 0:
    print("Transfer speed must be positive.")
    speed_mbps = float(input("Transfer speed (Mbps): "))

# ---------- Collect each file size with a for loop + accumulator ----------
total_mb = 0
for file_number in range(1, number_of_files + 1):
    file_mb = float(input("Size of file " + str(file_number) + " (MB): "))
    while file_mb <= 0:
        print("File size must be positive.")
        file_mb = float(input("Re-enter file size (MB): "))
    total_mb = total_mb + file_mb

# ---------- Calculations ----------
total_gb = total_mb / 1024                  # 1024 MB = 1 GB for this lab
transfer_seconds = (total_mb * 8) / speed_mbps   # 8 megabits per megabyte

print("----- Batch Summary -----")
print("Files processed:", number_of_files)
print("Total size (MB):", round(total_mb, 2))
print("Total size (GB):", round(total_gb, 2))
print("Ideal transfer time (s):", round(transfer_seconds, 2))

# ---------- Decision 1: do the files fit? ----------
if total_gb <= available_gb:
    print("Storage result: FITS")
    print("Remaining GB:", round(available_gb - total_gb, 2))
else:
    print("Storage result: DOES NOT FIT")
    print("Shortfall GB:", round(total_gb - available_gb, 2))

# ---------- Decision 2: classify transfer time ----------
if transfer_seconds < 60:
    print("Transfer category: short")
elif transfer_seconds <= 600:
    print("Transfer category: moderate")
else:
    print("Transfer category: long")

# Simplified estimate: real transfers are slower (protocol overhead, network changes).
