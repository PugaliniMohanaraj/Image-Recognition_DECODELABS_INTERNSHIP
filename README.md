# AI Document Reader (OCR) - Enterprise Web App

Welcome to the AI Industrial Training Kit: Document Intelligence Project! We have upgraded this project from a simple Python CLI script into a full-fledged, Ultra-Premium Web Application using Flask, OpenCV, Pytesseract, and modern web technologies.

## 📁 Folder Structure
```text
project_folder/
│── app.py                 # The Flask backend API server
│── ocr_engine.py          # Our isolated Computer Vision & OCR logic module
│── index.html             # The Ultra-Premium HTML frontend
│── style.css              # Custom styling (Glassmorphism, Animations, Dark Mode)
│── Run_Backend.bat        # Easy 1-click startup script for Windows users
│── sample.png             # A sample document image to test the OCR
│── README.md              # This documentation file
│── uploads/               # Temporary storage for processed images
```

## 🛠️ Required Libraries & Installation
This project requires several Python packages and the external Tesseract-OCR software engine.

### Step 1: Install Python Packages
Open your terminal (or Command Prompt) and run:
```bash
pip install flask flask-cors opencv-python pytesseract numpy
```

### Step 2: Install Tesseract-OCR Engine
`pytesseract` is a Python wrapper; it requires the actual Tesseract software installed on your system.
- **Windows**: Download the installer
- **Mac**: `brew install tesseract`
- **Linux**: `sudo apt install tesseract-ocr`

*Note: The `ocr_engine.py` script is pre-configured to look for Tesseract at `C:\Program Files\Tesseract-OCR\tesseract.exe` for Windows users.*

## How to Run the Web App
1. Navigate to this `project_folder` in your File Explorer.
2. Double-click the **`Run_Backend.bat`** file. This will automatically start the Flask Python API server in the background on your machine (`http://127.0.0.1:5000`). Keep this terminal window open.
3. Double-click the **`index.html`** file. It will open in your default web browser.
4. Drag and drop any image with text into the Drop Zone. The frontend will communicate securely with the Python backend to process the image and instantly return the extracted data.

## Understanding the Workflow

### The Backend (Computer Vision)
Before feeding an image to the AI OCR engine, we must clean it up to maximize accuracy. This happens in `ocr_engine.py`:
1. **Grayscale**: Color information is irrelevant for reading text. We reduce the image from 3 channels to 1.
2. **Gaussian Blur**: We smooth the image slightly to remove sharp, high-frequency "noise" pixels.
3. **Adaptive Thresholding**: We convert the image into a pure black-and-white (binary) format. Adaptive thresholding dynamically calculates the black/white cutoff for different regions independently, handling shadows and lighting inconsistencies flawlessly.

### The Frontend (Decoupled Architecture)
The user interface is entirely decoupled from the backend. The HTML/CSS runs statically in your browser and uses `fetch()` API calls to send images to the Python server. The server responds with JSON data containing the extracted text and a Base64 encoded string of the binary image mapping, which the frontend renders dynamically.
