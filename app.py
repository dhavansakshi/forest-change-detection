from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import uuid
from werkzeug.utils import secure_filename
from datetime import datetime
from detector import analyze_forest_change, analyze_single_image_ml

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = "static/uploads"
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_file(file):
    """Save uploaded file with unique name"""
    if not file or file.filename == '':
        return None
    
    if not allowed_file(file.filename):
        return None
    
    # Generate unique filename
    ext = secure_filename(file.filename).rsplit('.', 1)[1].lower()
    unique_name = f"{uuid.uuid4()}_{datetime.now().timestamp()}.{ext}"
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_name)
    
    try:
        file.save(filepath)
        return unique_name
    except Exception as e:
        print(f"Error saving file: {e}")
        return None

@app.route("/", methods=["GET", "POST"])
def index():
    """Main page - handles both GET (display form) and POST (file uploads)"""
    if request.method == "POST":
        try:
            before = request.files.get("before")
            after = request.files.get("after")
            
            # Case 1: Both images uploaded - Change detection mode
            if before and before.filename and after and after.filename:
                # Validate files
                if not allowed_file(before.filename) or not allowed_file(after.filename):
                    return render_template("index.html", error="Invalid file format. Please upload PNG, JPG, GIF, BMP, or WebP images."), 400
                
                # Save files
                before_name = save_uploaded_file(before)
                after_name = save_uploaded_file(after)
                
                if not before_name or not after_name:
                    return render_template("index.html", error="Failed to upload files. Please try again."), 400
                
                before_path = os.path.join(app.config['UPLOAD_FOLDER'], before_name)
                after_path = os.path.join(app.config['UPLOAD_FOLDER'], after_name)
                
                # Analyze
                result = analyze_forest_change(before_path, after_path)
                
                return render_template(
                    "result.html",
                    result=result,
                    before_img=before_name,
                    after_img=after_name
                )
            
            # Case 2: Single image uploaded - Single image analysis mode
            elif before and before.filename:
                # Validate file
                if not allowed_file(before.filename):
                    return render_template("index.html", error="Invalid file format. Please upload PNG, JPG, GIF, BMP, or WebP images."), 400
                
                # Save file
                image_name = save_uploaded_file(before)
                
                if not image_name:
                    return render_template("index.html", error="Failed to upload file. Please try again."), 400
                
                image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_name)
                
                # Analyze
                result = analyze_single_image_ml(image_path)
                
                return render_template(
                    "single_result.html",
                    result=result,
                    image=image_name
                )
            
            else:
                return render_template("index.html", error="Please upload at least one image to analyze."), 400
        
        except RequestEntityTooLarge:
            return render_template("index.html", error="File too large. Maximum size is 50MB."), 413
        except Exception as e:
            print(f"Error processing request: {e}")
            return render_template("index.html", error="An error occurred during analysis. Please try again."), 500
    
    return render_template("index.html")

@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint for monitoring"""
    return jsonify({
        "status": "healthy",
        "service": "Forest Change Detection API",
        "timestamp": datetime.now().isoformat()
    }), 200

@app.errorhandler(404)
def page_not_found(error):
    """Handle 404 errors"""
    return render_template("404.html"), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template("500.html"), 500

@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large errors"""
    return render_template("index.html", error="File too large. Maximum size is 50MB."), 413

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

