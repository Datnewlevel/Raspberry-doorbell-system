from flask import Flask
import os

CAMERA_FOLDER = "/home/pi/camera/Final_project_course"
LOG_FILE_NAME = CAMERA_FOLDER + "/photo_log.txt"
previous_line_counter = 0

app = Flask(__name__, static_url_path=CAMERA_FOLDER, static_folder=CAMERA_FOLDER)

@app.route("/")
def index():
    return "Hello"

@app.route("/check-photos")
def check_photo():
    global previous_line_counter
    line_counter = 0
    if os.path.exists(LOG_FILE_NAME):
        last_photo_file_name = ""
        with open(LOG_FILE_NAME, "r") as f:
            for line in f:
                line_counter += 1
                last_photo_file_name = line.rstrip()
        difference = line_counter - previous_line_counter
        previous_line_counter = line_counter
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    margin: 20px;
                    padding: 0;
                }}
                .info {{
                    margin-bottom: 15px;
                    font-size: 16px;
                }}
                img {{
                    max-width: 100%;
                    height: auto;
                    display: block;
                    margin-top: 10px;
                    border: 2px solid #ddd;
                    border-radius: 5px;
                }}
            </style>
        </head>
        <body>
            <div class="info">
                <strong>{difference} new photos</strong> since your last check
            </div>
            <div class="info">
                Last photo: {last_photo_file_name}
            </div>
            <img src="{last_photo_file_name}" alt="Latest photo">
        </body>
        </html>
        """
        
        return html
    else:
        return "No photo available"
    
app.run(host="0.0.0.0", port=5000)