from urllib.parse import urlencode, parse_qs
params={"q":"computer learning","lang":"gu","level":"beginner"}
query=urlencode(params)
print("Encoded:", query)
print("Parsed:", parse_qs(query))
