import textwrap
notice = "Computer practical sessions begin at nine and students should bring their notebooks."
lines = textwrap.wrap(notice, width=24)
print("\\n".join(lines))
print("Lines:", len(lines))
