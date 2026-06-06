# Agar.io Auto Character Maker

A simple and lightweight automation tool to draw any custom image on the **Agar.io** character creation canvas using browser console injection.

## Features
- **No Mouse Takeover:** Unlike PyAutoGUI, this doesn't hijack your cursor. It injects the image directly into the browser's HTML5 canvas.
- **Universal Image Support:** Converts any image (PNG, JPG, BMP, etc.) into a base64 injection payload.
- **Native File Picker:** Features a simple Windows file dialog to easily pick your source image.

## Files
- `generate_js.py`: The Python script that opens a file picker, reads the image, and converts it into JavaScript code.
- `draw_skin.js`: The generated JavaScript code containing your base64-encoded image payload.
- `NPC.png`: The source character image.

## How to Use

### Step 1: Generate the JavaScript Code
1. Make sure you have Python installed.
2. Run the script:
   ```bash
   python generate_js.py
   ```
3. A file selector will pop up. Choose your image file (e.g., `NPC.png`).
4. This will create or update the `draw_skin.js` file in the same directory.

### Step 2: Inject the Image into Agar.io
1. Open your browser and navigate to the **Agar.io** skin creator.
2. Open `draw_skin.js` and copy all of its text content.
3. Open your browser's Developer Tools Console (Press `F12` or `Ctrl + Shift + I` -> click **Console**).
4. Paste the copied code and hit `Enter`.
5. Your custom image will instantly draw on the circular canvas. Click **Save** in the game UI!

## License
MIT License
