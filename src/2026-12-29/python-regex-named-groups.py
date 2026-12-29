import re
text = "LAB-482-ROUTER"
match = re.fullmatch(r"(?P<site>[A-Z]+)-(?P<id>\d+)-(?P<kind>[A-Z]+)", text)
print(match.groupdict() if match else "No match")
