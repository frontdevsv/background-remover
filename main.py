from rembg import remove
from PIL import Image
import io

input_path = "import.jpg"
output_path = "output.png"


with open(input_path, "rb") as i:
    with open(output_path, "wb") as o:
        input_file = i.read()
        output_file = remove(input_file)
        o.write(output_file)