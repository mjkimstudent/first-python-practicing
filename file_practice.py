
with open("file.txt", "w") as f:
    f.write("This is my first file created using python!!!!")
    f.write("\nHello world!")

with open("file.txt", "r+") as f:
    content = f.read()
    f.close()