import base64
import os
import tkinter as tk
from tkinter import filedialog

def main():
    # Hide the main tkinter window
    root = tk.Tk()
    root.withdraw()
    
    print("=" * 60)
    print("Agar.io Skin JS Generator")
    print("=" * 60)
    print("Please select the image you want to draw in Agar.io...")
    
    # Open file dialog to select image
    file_path = filedialog.askopenfilename(
        title="Select Image File",
        filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.webp;*.bmp")]
    )
    
    if not file_path:
        print("No file selected. Exiting.")
        return
        
    print(f"\nReading image: {file_path}")
    try:
        with open(file_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
    except Exception as e:
        print(f"Error reading image: {e}")
        return
        
    js_code = f"""// Find the 512x512 canvas used for skin drawing
const canvas = Array.from(document.querySelectorAll('canvas')).find(c => c.width === 512 && c.height === 512);

if (!canvas) {{
    console.error("Could not find the drawing canvas! Make sure you are on the skin creation screen.");
}} else {{
    const ctx = canvas.getContext('2d');
    const img = new Image();
    img.onload = function() {{
        // Clear the canvas
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        // Draw the image centered on the canvas
        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        console.log("Image drawn successfully! Click Save.");
    }};
    img.src = "data:image/png;base64,{encoded_string}";
}}
"""

    output_path = os.path.join(os.path.dirname(file_path), "draw_skin.js")
    
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(js_code)
        print(f"\n[Success] JavaScript code generated successfully!")
        print(f"File saved to: {output_path}")
        print("\nHow to use:")
        print("1. Open 'draw_skin.js' and copy all of its text content.")
        print("2. Go to Agar.io's skin creator in your browser.")
        print("3. Open browser console (F12 -> Console), paste the code, and press Enter.")
        print("4. Click Save!")
    except Exception as e:
        print(f"Error writing output file: {e}")

if __name__ == "__main__":
    main()
