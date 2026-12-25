def p(*t): return "".join(f"<p>{x}</p>" for x in t)
def ul(*t): return "<ul>" + "".join(f"<li>{x}</li>" for x in t) + "</ul>"
def ol(*t): return "<ol>" + "".join(f"<li>{x}</li>" for x in t) + "</ol>"
