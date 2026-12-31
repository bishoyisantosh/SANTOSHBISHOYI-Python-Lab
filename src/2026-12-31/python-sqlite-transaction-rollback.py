import sqlite3
c=sqlite3.connect(":memory:")
c.execute("create table stock(item text, qty integer)")
c.execute("insert into stock values (?,?)",("Pen",12)); c.commit()
try:
 c.execute("insert into stock values (?,?)",("Book",8)); raise RuntimeError("rollback demo")
except RuntimeError: c.rollback()
print("rows after rollback:",c.execute("select count(*) from stock").fetchone()[0])
c.close()
