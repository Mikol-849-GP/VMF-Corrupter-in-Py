with open("map.vmf", "r") as f:
    lines = f.readlines()

corrupted = []
for line in lines:
    if "texture" in line:
        line = line.replace("aligned", "misaligned")
    if "door" in line:
        line += "// now floats\n"
    corrupted.append(line)

corrupted.append("// secret room: spaghetti chamber\n")
with open("map_cursed.vmf", "w") as f:
    f.writelines(corrupted)
