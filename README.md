# Installation Steps

## 1. Requirements (already mentioned separately in frontend and backend README also)
- Python 3.10+
- Node.js and npm
- PostgreSQL
- ngrok
- Twilio WhatsApp Sandbox

------------------------------------------------------------
# 2. Backend Setup

cd backend

python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt

psql -U postgres

CREATE DATABASE whatsapp_reviews;

Create a .env file inside backend folder with:

DATABASE_URL=postgresql://postgres:<your_password>@localhost:5432/whatsapp_reviews

Start backend:

bash run.sh

------------------------------------------------------------
# 3. ngrok Setup

ngrok http 8000

Copy the HTTPS URL you get.

------------------------------------------------------------
# 4. Twilio Setup

Go to Twilio Console → WhatsApp Sandbox

Set webhook:

https://your-ngrok-url/api/whatsapp/webhook

Method: POST

------------------------------------------------------------
# 5. Frontend Setup

cd frontend

npm install

npm run dev

Ensure API URL in src/services/api.js is:

const API_BASE = "http://localhost:8000";

------------------------------------------------------------
# 6. Running the System

Run backend
Run ngrok
Run frontend

Send message to Twilio WhatsApp sandbox number and test the flow.
Open dashboard at:

http://localhost:5173
