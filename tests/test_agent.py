
from app.agents.tester import check_python_syntax

code = """
def add(a, b):
    return a + b

print(add(10, 20))
"""

result = check_python_syntax(code)

print(result)
