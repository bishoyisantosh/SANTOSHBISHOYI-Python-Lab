from functools import singledispatch
@singledispatch
def describe(value): return f"text: {value}"
@describe.register
def _(value: int): return f"number doubled: {value*2}"
@describe.register
def _(value: bool): return f"boolean: {value}"
for item in (42, True, "hello"): print(type(item).__name__, "=>", describe(item))
