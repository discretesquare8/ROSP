# EduGuide - Admission Guidance Portal & Chatbot (ROSP)

EduGuide is a comprehensive web portal designed to assist prospective engineering students with their admission processes. It features an automated Chatterbot-based chatbot, an interactive college directory filtered by city/rank, Google Authentication, Google Drive document integration, and a calendar scheduler.

---

## Features

1. **AI Chatbot (EduGuide)**:
   - Built on `ChatterBot` with custom dialog corpus.
   - Interactive CLI chatbot option (`chatbot.py`) and a Flask web chatbot (`/chatbot`).
   - Answers FAQs regarding admission terms (Freeze, Slide, Float, Merit lists), CET percentiles, and forms.
2. **College Directory**:
   - Displays top engineering colleges in Maharashtra (Mumbai, Nashik, Pune, Nagpur).
   - Allows filtering by city and top ranks.
   - Powered by MongoDB data.
3. **Google Integration**:
   - Login via Google OAuth.
   - View, upload, and delete files directly on Google Drive (`google_drive.py`).
4. **Twilio SMS / WhatsApp Webhook**:
   - Integration setup (`/bot` endpoint) for text messaging-based queries.

---

## Technology Stack

- **Backend**: Python Flask (`app.py`), Node.js/Express (`server.js` - optional backend alternative)
- **Database**: MongoDB (local or cloud URI)
- **Frontend**: HTML5, CSS3 (with custom underwater themed layouts, gradients, and subtle micro-animations), Bootstrap, JS
- **Integration APIs**: Google Drive API, Google OAuth 2.0, Twilio

---

## Setup & Installation

### Prerequisites
- Python 3.8+
- Node.js & npm (if using the Express backend)
- MongoDB instance running locally on port `27017`

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set Environment Variables
Create a `.env` file in the root directory (do not commit this to Git) with the following parameters:
```env
FLASK_SECRET_KEY=your_flask_secret_key_here
CLIENT_ID=your_google_client_id
CLIENT_SECRET=your_google_client_secret
MONGODB_URI=mongodb://localhost:27017/
```

### Step 3: Run Database Seeding
The MongoDB colleges database will auto-seed from `static/js/college.js` when the Flask app starts for the first time. Alternatively, you can seed it manually:
```bash
python seed_db.py
```

### Step 4: Run the Application
Start the Flask application server:
```bash
python app.py
```
Open your browser and navigate to `http://localhost:5000`.

---

## Project Structure

```
├── app.py                # Main Flask web application entry point
├── chatbot.py            # CLI-based chatbot script & training setup
├── seed_db.py            # MongoDB seeder script (reads static/js/college.js)
├── google_auth.py        # Google OAuth authentication blueprint
├── google_drive.py       # Google Drive file operations blueprint
├── server.js             # Node/Express API server (optional)
├── static/               # CSS, JS, images, logos
├── templates/            # HTML templates (dashboard, login, college, etc.)
├── requirements.txt      # Python dependencies list
└── package.json          # Node dependencies list
```
