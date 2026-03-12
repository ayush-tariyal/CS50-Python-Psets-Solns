import sys
import os
from PIL import Image, ImageOps

ext_list = []

for f in sys.argv[1:]:
    fn, fext = os.path.splitext(f)
    ext_list.append(fext)
    
# print(ext_list)

if len(sys.argv) <= 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) >= 4:
    sys.exit("Too many command-line arguments")    
else:
    if ext_list[0] == ext_list[1]:
        shirt = Image.open("shirt.png")
        size = shirt.size
        # print(size)

        try:
            muppet = Image.open(sys.argv[1])
            # size_2 = muppet.size
            # print(size_2)
            # muppet.show()
        except FileNotFoundError:
            sys.exit("Input does not exist")
            
        resized_img = ImageOps.fit(image = muppet, size = size, method=3, bleed=0.0, centering=(0.5, 0.5))
        # resized_img.show()
        # print(resized_img.size)
    
        # image paste
        resized_img.paste(shirt, mask=shirt)
        resized_img.show()
    
        resized_img.save(sys.argv[2])
    else:
        sys.exit("Input and output have different extensions")