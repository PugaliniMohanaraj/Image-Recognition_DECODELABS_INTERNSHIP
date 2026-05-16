from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from ocr_engine import process_image

app = Flask(__name__)
CORS(app)  # This allows the HTML file to securely talk to the Python backend

# Ensure the uploads directory exists
UPLOAD_FOLDER = os.path.join('uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/upload', methods=['POST'])
def upload_file():
    # Check if the post request has the file part
    if 'image' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['image']
    
    # If the user does not select a file, the browser submits an empty file without a filename.
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    if file:
        # Save the file temporarily
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        
        # Process the image using our OCR engine
        result = process_image(filepath)
        
        # Return the extracted text and base64 processed image back to the frontend
        return jsonify({
            "text": result.get("text", ""),
            "processed_image_b64": result.get("processed_image_b64", ""),
            "error": result.get("error")
        })

if __name__ == '__main__':
    # Run the web server
    print("\n" + "="*50)
    print("AI OCR Backend API is Running!")
    print("CORS is enabled.")
    print("="*50 + "\n")
    app.run(debug=True, port=5000)
