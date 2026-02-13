from gpiozero import MotionSensor, LED, Button
from signal import pause
from picamzero import Camera
import time
import os
import yagmail

# Global variables
motion_detected_flag = False  
last_time_photo_taken = time.time() - 100
MIN_DURATION_BETWEEN_PHOTOS = 30.0
CAMERA_FOLDER = "/home/pi/camera/Final_project_course"
LOG_FILE_NAME = CAMERA_FOLDER + "/photo_log.txt"

# Remove log file
if os.path.exists(LOG_FILE_NAME):
    os.remove(LOG_FILE_NAME)
    print("Previous log file removed") 

# Setup yagmail
password = ""
with open("/home/pi/.local/share/.email_password", "r") as f:
    password = f.read().rstrip()
yag = yagmail.SMTP("datnewlevel@gmail.com", password)
print("Email setup OK")

# Setup GPIO
pir = MotionSensor(4)
led = LED(17)  
button = Button(26, bounce_time=0.05)  
print("GPIOs setup OK")

# Setup camera
camera = Camera()
camera.flip_camera(hflip=True, vflip=True)
time.sleep(2)
print("Camera is ready")

if not os.path.exists(CAMERA_FOLDER):
    os.makedirs(CAMERA_FOLDER)

print("Everything has been setup")

def take_photo(camera, folder_path):
    file_name = folder_path + "/img_" + str(int(time.time())) + ".jpg"
    camera.take_photo(file_name)
    return file_name

def update_photo_log_file(log_file_name, photo_file_name):
    with open(log_file_name, "a") as f:
        f.write(photo_file_name)
        f.write("\n")

def send_photo_to_email(yagmail_client, file_name):
    try:
        yagmail_client.send(to="your_email_address@example.com",
                            subject="New photo from Raspberry Pi",
                            contents="Hello from raspberry pi",
                            attachments=file_name)
        print("Email sent successfully")
    except Exception as e:
        print(f"Error sending email: {e}")

def motion_detected():
    global motion_detected_flag
    motion_detected_flag = True
    led.blink(on_time=0.5, off_time=0.5)  # LED blinks
    print("Motion detected! Press button to take photo")
    
def motion_finished():
    global motion_detected_flag
    motion_detected_flag = False
    led.off()
    print("No motion detected")

def button_pressed():
    global last_time_photo_taken, motion_detected_flag
    
    if motion_detected_flag:
        if time.time() - last_time_photo_taken > MIN_DURATION_BETWEEN_PHOTOS:
            last_time_photo_taken = time.time()
            print("Taking a photo and sending it by email...")
            led.on()  # LED stays on while taking photo
            
            try:
                photo_file_name = take_photo(camera, CAMERA_FOLDER)
                update_photo_log_file(LOG_FILE_NAME, photo_file_name)
                send_photo_to_email(yag, photo_file_name)
                print("Photo taken and sent!")
            except Exception as e:
                print(f"Error: {e}")
            
            # After taking photo, if motion still detected, LED continues blinking
            if motion_detected_flag:
                led.blink(on_time=0.5, off_time=0.5)
            else:
                led.off()
        else:
            print(f"Please wait {MIN_DURATION_BETWEEN_PHOTOS - (time.time() - last_time_photo_taken):.0f}s before taking another photo")
    else:
        print("No motion detected! Cannot take photo.")

# Assign events
pir.when_motion = motion_detected
pir.when_no_motion = motion_finished
button.when_pressed = button_pressed
print("System ready! Waiting for motion...")
pause()