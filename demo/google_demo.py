import os
import sys
from google import genai
from PIL import Image
from dotenv import load_dotenv

"""
This script demonstrates how to use the Gemini API to analyze an image of a plant and provide a diagnosis of potential diseases.
To run this script:
1. Install the required libraries:
   pip install -r requirements.txt
2. Set up your environment variables in a .env file with your Gemini API key:
   GEMINI_API_KEY=your_api_key_here
3. Run the script with the path to your plant image:
    (example) python google_demo.py Image1.jpg
"""
def main():
    # Load environment variables from .env file.
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not found in environment variables.")
        sys.exit(1)

    if len(sys.argv) < 2:
        print("Usage: python google_demo.py <path_to_image>")
        sys.exit(1)

    image_path = sys.argv[1]
    if not os.path.exists(image_path):
        print(f"Error: Image '{image_path}' not found.")
        sys.exit(1)

    # Configure the Gemini API client
    try:
        client = genai.Client(api_key=api_key)
    except Exception as e:
        print(f"Error initializing client: {e}")
        sys.exit(1)

    # Define the model to use
    MODEL_NAME = "gemini-3-flash-preview"

    # The prompt to instruct the AI
    prompt = (
        "You are an expert plant pathologist and botanist. I have provided an image "
        "of a plant that appears to be suffering from a disease or disorder. "
        "Please analyze the image carefully and identify the most likely disease "
        "affecting this plant. Provide the name of the disease, brief symptoms "
        "visible in the image that led to your conclusion, and a short suggestion "
        "for treatment or management, if possible."
    )

    print(f"Analyzing {image_path} with {MODEL_NAME}...")

    try:
        # Load the image
        img = Image.open(image_path)

        # Generate content with prompt and image
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=[prompt, img]
        )

        print("\n--- Diagnosis ---")
        print(response.text)
        print("-----------------")
    except Exception as e:
        print(f"An error occurred during diagnosis: {e}")

if __name__ == "__main__":
    main()
