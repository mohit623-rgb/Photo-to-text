from django.shortcuts import render
from PIL import Image
import pytesseract

# Path to your Tesseract installation
pytesseract.pytesseract.tesseract_cmd = r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"

def home(request):
    text = ""
    error = ""

    if request.method == "POST":
        image = request.FILES.get("image")
        if image:
            try:
                img = Image.open(image)
                text = pytesseract.image_to_string(img)
            except Exception as e:
                error = f"Error while reading image: {e}"
        else:
            error = "Please select an image."

    # Always return to template with data
    return render(request, "home.html", {"text": text, "error": error})
