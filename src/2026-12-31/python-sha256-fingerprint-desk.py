import hashlib
for text in ("SANTOSHBISHOYI learning lab","SANTOSHBISHOYI Learning Lab"):
 print(hashlib.sha256(text.encode()).hexdigest())
