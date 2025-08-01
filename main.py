# Write mode 'w' - this creates a file and writes to it
file = open("file.txt", "w")
file.write("Hello! This is written in write mode.\n")
file.close()
print("✅ File written in 'w' mode.")

# Read mode 'r' - this reads the file
file = open("file.txt", "r")
print("📖 Reading file in 'r' mode:")
print(file.read())
file.close()

# Append mode 'a' - this adds more text at the end
file = open("file.txt", "a")
file.write("This line is added in append mode.\n")
file.close()
print("➕ Line added in 'a' mode.")

# Read and Write mode 'r+'
file = open("file.txt", "r+")
file.write("Start updated using 'r+'.\n")
file.seek(0)
print("📖 Reading after 'r+':")
print(file.read())
file.close()

# Write and Read mode 'w+' - this clears old content
file = open("file.txt", "w+")
file.write("All content replaced by 'w+'.\n")
file.seek(0)
print("📖 Reading after 'w+':")
print(file.read())
file.close()

# Append and Read mode 'a+'
file = open("file.txt", "a+")
file.write("Added this line in 'a+'.\n")
file.seek(0)
print("📖 Reading after 'a+':")
print(file.read())
file.close()
