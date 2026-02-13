# Raspberry Pi Doorbell System

A motion-activated doorbell system for Raspberry Pi that captures photos when motion is detected and sends them via email. The system also includes a web interface to view captured photos.

## Features

- Motion detection using PIR sensor
- LED indicator for motion status
- Manual photo capture with button press
- Automatic email notification with photo attachment
- Web interface to view captured photos
- Photo logging system

## Hardware 

- Raspberry Pi 5
- PIR Motion Sensor (connected to GPIO 4)
- LED (connected to GPIO 17)
- Push Button (connected to GPIO 26)
- Raspberry Pi Camera Module V2

## Software Requirements

- Python 3
- Thonny IDE (pre-installed on Raspberry Pi OS)
- gpiozero
- picamzero
- yagmail
- Flask

## Development Environment

This project is developed using Thonny IDE, which comes pre-installed on Raspberry Pi OS. Thonny provides a simple and user-friendly interface for Python development.

To open Thonny:
- Click on the Raspberry Pi menu
- Navigate to Programming > Thonny Python IDE

## Installation

1. Install required Python packages:

```bash
pip3 install gpiozero picamzero yagmail flask
```

Alternatively, you can install packages from within Thonny:
- Go to Tools > Manage packages
- Search and install each package: gpiozero, picamzero, yagmail, flask

2. Create the camera folder:

```bash
mkdir -p /home/pi/camera/Final_project_course
```

3. Set up email credentials:

Create a password file for email authentication:

```bash
mkdir -p /home/pi/.local/share
echo "your_app_password" > /home/pi/.local/share/.email_password
```

Note: For Gmail, you need to generate an App Password from your Google Account settings.

## Configuration

### Important: Configure Email Address

Before running the system, you must change the recipient email address in code1.py at line 56:

Open code1.py and locate line 56:
```python
yagmail_client.send(to="your_email_address@example.com",
```

Replace "your_email_address@example.com" with your actual email address:
```python
yagmail_client.send(to="youremail@gmail.com",
```

### Hardware Connections

Connect your hardware components as follows:
- PIR Motion Sensor: GPIO 4
- LED: GPIO 17
- Button: GPIO 26
- Camera: Camera port on Raspberry Pi

![Circuit Diagram](circuit_pir_sensor.png)

### Physical Setup

Here is the complete assembled system:

![Physical Setup](setup.jpg)

## Running the Code

### 1. Start the Doorbell System

Open a terminal on your Raspberry Pi and run the main doorbell application:

```bash
python3 code1.py
```

You can also run the code directly from Thonny by opening code1.py and pressing F5 or clicking the Run button.

The system will:
- Initialize all sensors and camera
- Wait for motion detection
- Blink the LED when motion is detected
- Take a photo and send it via email when you press the button

### 2. Start the Web Server (Optional)

In a separate terminal, run the web interface:

```bash
python3 code2.py
```

Note: If running code1.py from Thonny, you need to open a separate terminal window to run code2.py.

The web server will start on port 5000.

### 3. Access the Web Interface

Open a web browser and navigate to:

```
http://your_raspberry_pi_ip:5000/check-photos
```

Replace "your_raspberry_pi_ip" with your Raspberry Pi's IP address. You can find it by running:

```bash
hostname -I
```

![Web Server Interface](web_sever.PNG)

## Usage

1. When motion is detected:
   - The LED will start blinking
   - A message "Motion detected! Press button to take photo" will appear

2. Press the button to:
   - Take a photo
   - Save it to the camera folder
   - Send it to your configured email address

![Email Notification](Send_image_to_email.PNG)

3. The system enforces a 30-second delay between photos to prevent spam

4. Check the web interface to see:
   - Number of new photos since last check
   - The latest captured photo

## System Behavior

- Motion detected: LED blinks (0.5s on, 0.5s off)
- Taking photo: LED stays on
- No motion: LED is off
- Minimum time between photos: 30 seconds

## File Structure

- code1.py: Main doorbell system with motion detection and email functionality
- code2.py: Flask web server for viewing photos
- /home/pi/camera/Final_project_course/: Photo storage directory
- photo_log.txt: Log file tracking all captured photos

## Troubleshooting

### Email not sending
- Verify your email password file exists and contains the correct app password
- Check your email provider settings (Gmail requires App Password)
- Ensure internet connection is active

### Camera not working
- Verify camera is properly connected
- Enable camera interface in Raspberry Pi configuration: `sudo raspi-config`
- Check camera module: `vcgencmd get_camera`

### GPIO errors
- Run the script with appropriate permissions
- Verify correct GPIO pin connections
- Check if GPIO pins are already in use by another process

### Web interface not accessible
- Verify Flask is installed correctly
- Check if port 5000 is not blocked by firewall
- Ensure Raspberry Pi is connected to the network

## Notes

- The log file (photo_log.txt) is cleared every time code1.py starts
- Photos are named with Unix timestamps (img_timestamp.jpg)
- The web interface auto-refreshes photo count on each visit
- Make sure the camera folder path matches in both code1.py and code2.py

## Security Recommendations

- Change default GPIO pins if needed
- Use strong email app passwords
- Restrict file permissions on the password file: `chmod 600 /home/pi/.local/share/.email_password`
- Consider adding authentication to the web interface for production use
