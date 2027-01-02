from collections import ChainMap
defaults={"theme":"light","language":"en","level":"standard"}
school={"theme":"blue","language":"gu"}
user={"theme":"dark"}
settings=ChainMap(user,school,defaults)
for key in ("theme","language","level"): print(f"{key}: {settings[key]}")
print("Lookup order: user -> school -> defaults")
