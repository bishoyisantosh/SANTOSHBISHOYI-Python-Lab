from dataclasses import dataclass,fields
@dataclass(slots=True)
class Student:
 name:str
 grade:int
s=Student("Asha",10)
print(s)
print([f.name for f in fields(s)])
print("has __dict__:",hasattr(s,"__dict__"))
