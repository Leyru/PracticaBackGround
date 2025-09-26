from rembg import remove
from PIL import Image
Entrada="ImagenFondo2.png"
Salida="ImagenSFondo2.png"

inp= Image.open(Entrada)
output = remove(inp)
output.save(Salida)
Image.open(Salida)