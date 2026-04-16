import subprocess
from pathlib import Path

input = Path("data/sample/00_main.in")
ans = Path("data/sample/00_main.ans")
output = Path("data/sample/00_main.out")
code = Path("templates/files_template.py")

result = subprocess.run(
    ["python", str(code)], # python templates/tournament_template.py
    stdin = open(input, "r"), # < path/00_main.in
    stdout = subprocess.PIPE, # > path/00_main.out
    text = True # in string format
)

output.write_text(result.stdout.strip() + "\n")

expected = ans.read_text().strip()
actual = result.stdout.strip()

if expected == actual:
    print("TRUE")
else:
    print("FALSE\n")
    print("expected:\n", expected)
    print("\nactual:\n", actual)