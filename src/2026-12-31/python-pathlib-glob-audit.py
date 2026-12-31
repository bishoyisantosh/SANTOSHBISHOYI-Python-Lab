from pathlib import Path
paths=[Path(x) for x in ("marks.csv","attendance.csv","reports/term1.pdf","images/logo.png")]
for pattern in ("*.csv","reports/*.pdf","images/*.png"):
 print(pattern,[str(p) for p in paths if p.match(pattern)])
