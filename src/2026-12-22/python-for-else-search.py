import sys

target = sys.argv[1] if len(sys.argv) > 1 else "PC"
checked = []
for device in ["PC", "SSD", "Printer"]:
    checked.append(device)
    if device == target:
        result = "break ran"
        break
else:
    result = "else ran"
print(f"Checked: {', '.join(checked)} | {result}")
