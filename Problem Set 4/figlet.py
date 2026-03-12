from pyfiglet import Figlet
import sys
from random import choice

figlet = Figlet()
font_list = figlet.getFonts()

if len(sys.argv) == 1:
    inp = input("Input: ")
    figlet.setFont(font=choice(font_list))
    print(f"Output {figlet.renderText(inp)}")
    
elif sys.argv[1] == "-f" or sys.argv[1] == "--font":
    if sys.argv[2] in font_list:
        inp = input("Input: ")
        figlet.setFont(font=sys.argv[2])
        print(f"Output {figlet.renderText(inp)}")
    else:
        sys.exit("Invalid usage")
    
else:
    sys.exit("Invalid usage")
    
        
    