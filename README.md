# SteganoTool 🕵️‍♂️🔐

SteganoTool is a simple Flask-based application for performing **image steganography** (hiding and extracting secret messages inside images).  
This project is containerized with **Docker** for easy setup and deployment.

later: A web-based steganography tool built with Python and Flask that allows users to hide a secret text message within an image file and later extract it. This project demonstrates a classic cybersecurity technique through a containerized web application.

---

## 🚀 Features
- Hide secret messages inside images
- Extract hidden messages from images
- Lightweight Flask backend
- Fully containerized with Docker

---

## 🛠️ Requirements
- [Docker](https://docs.docker.com/get-docker/) installed on your system

---

## Features

-   **Encode:** Upload a PNG or BMP image and a secret message to generate a new image with the message hidden inside.
-   **Decode:** Upload a previously encoded image to reveal the hidden secret message.
-   **Error Handling:** Provides user feedback for invalid file types or when a message is too large for the chosen image.

## Tech Stack

-   **Backend:** Python, Flask
-   **Steganography Logic:** `stegano`, `Pillow`
-   **Containerization:** Docker
-   **Deployment:** Hosted on AWS EC2
-   **Frontend:** HTML, CSS


## ▶️ Run Locally (without Docker)

# SteganoTool 🕵️‍♂️

SteganoTool is a **web-based steganography tool** built with **Python (Flask)**.  
It allows you to:
- Hide secret text messages inside images  
- Extract hidden messages from encoded images  

You can run the app **locally** or using **Docker**.

---
## ▶️ Run Locally 

1. Install dependencies:
   ```bash
    pip install -r requirements.txt

Start the Flask app:
    python app.py
    http://127.0.0.1:5000

2  🐳 Run with ( Docker) .... for me : docker run -d -p 5000:5000 steganotool

1. Build the Docker Image

From the project root:       docker build -t steganotool .

2. Run the Docker Container

Option A — Access at port 5000:
 
    docker run -d --name steganotool -p 5000:5000 steganotool
    Visit:   http://localhost:5000

Option B — Access at port 8000 (host) → mapped to 5000 (container):

docker run -d --name steganotool -p 8000:5000 steganotool

Visit:  Open your web browser and navigate to `http://localhost:5000`.


🔧 Managing Docker Containers

Check running containers: docker ps
View logs:                docker logs steganotool
Stop the container:       docker stop steganotool

Remove the container:     docker rm steganotool
⚠️ If you get an error like
1. Build the Docker Image
    

