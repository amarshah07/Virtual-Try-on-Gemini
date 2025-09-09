from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO

# Initialize client with your API key
client = genai.Client(api_key="AIzaSyCA6DjyXomC-P_cRNvgaxYVeAFqBaZg5Hk")

# Load your images
dress_image = Image.open("top.webp")   # image of the clothing
model_image = Image.open("girl.jpg")   # image of the person

# Define your instruction
text_input = """
Overlay the given clothing item onto the person realistically, making it look like they are wearing it. keep it clean and professional. check the fit and adjust the clothing item to match the person's pose and body shape.
"""

# Send request to Gemini
response = client.models.generate_content(
    model="gemini-2.5-flash-image-preview",  # new image-capable model
    contents=[dress_image, model_image, text_input],
)

# Extract image from response
image_parts = [
    part.inline_data.data
    for part in response.candidates[0].content.parts
    if part.inline_data
]

# Save & show
if image_parts:
    output = Image.open(BytesIO(image_parts[0]))
    output.save("virtual_tryon.png")
    output.show()
