# WhatsApp Bot with Flask and Twilio

A simple WhatsApp bot built using **Flask** and **Twilio** that interacts with users and collects basic information (name, age, programming language preference).

---

## Features

- Conversational flow using WhatsApp
- Collects user information step by step
- Stores user progress in memory
- Supports restarting the conversation
- Easily extensible for more questions or functionality

---

## Tech Stack

- **Python 3.10+**
- **Flask** – Web framework
- **Twilio** – WhatsApp messaging API

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/USERNAME/REPO.git
cd REPO

Create a virtual environment and activate it:

python -m venv .venv
# Windows
.\.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate


Install dependencies:

pip install -r requirements.txt


Make sure you have Flask and twilio installed. You can also create a requirements.txt with:

Flask
twilio

Usage

Run the Flask app:

python app.py


Expose your local server using ngrok (or deploy to a server):

ngrok http 5000


Configure your Twilio WhatsApp sandbox to use the ngrok URL:

https://your-ngrok-url/whatsapp


Start chatting with your bot on WhatsApp!

Conversation Flow

Bot asks for your name

Bot asks for your age

Bot asks which programming language you want to learn

Bot summarizes your answers

Type restart to start over
