import sys, random
from pyfiglet import Figlet

figlet = Figlet()

if len(sys.argv) == 1:
    s = str(input("Input: "))
    f = random.choice(figlet.getFonts())
    figlet.setFont(font=f)
    print(f"Output:\n{figlet.renderText(s)}")
elif len(sys.argv) == 3 and (sys.argv[1] == "-f" or sys.argv[1] == "--font") and sys.argv[2] in figlet.getFonts():
    s = str(input("Input: "))
    f = sys.argv[2]
    figlet.setFont(font=f)
    print(f"Output:\n{figlet.renderText(s)}")
else:
    sys.exit("Invalid usage")
