#  Fashion Outfit Generator

An AI-powered fashion recommendation web application built using **Flask, JavaScript, and AI Image Generation API**.

This application suggests outfits based on occasion and gender, generates an AI fashion image, and provides voice output of the suggestion.

---

##  Features

- Occasion-based outfit suggestions
- Gender-specific styling logic
- AI-generated fashion image
- Text-to-speech voice output
- Modern glassmorphism UI
- Real-time frontend + backend interaction

---

##  Tech Stack

- Backend: Python (Flask)
- Frontend: HTML, CSS, JavaScript
- AI Image API: ClipDrop (Text-to-Image)
- Text-to-Speech: pyttsx3
- Version Control: Git & GitHub

---

## Installation Guide

Follow these steps to run the project locally:

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/fashion-outfit-generator.git
cd fashion-outfit-generator
```

---

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

---

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

If `requirements.txt` is missing:

```bash
pip install flask requests pyttsx3
```

---

### 4. Set Environment Variable (Important)

You must set your own ClipDrop API key.

**Windows (Git Bash)**
```bash
export CLIPDROP_API_KEY=your_api_key_here
```

**Windows (CMD)**
```bash
set CLIPDROP_API_KEY=your_api_key_here
```

**Mac/Linux**
```bash
export CLIPDROP_API_KEY=your_api_key_here
```

⚠️ Never hardcode your API key in the source code.

---

### 5.Run the Application

```bash
python app.py
```

You should see:

```
Running on http://127.0.0.1:5000
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

##  How It Works

1. User selects occasion and gender.
2. Flask backend generates a fashion combination.
3. The suggestion is converted into speech.
4. AI API generates a fashion image.
5. Frontend displays text, image, and audio.

---

## Project Structure

```
fashion-outfit-generator/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── script.js
    ├── generated images
    └── generated audio
```

---

##  Important Notes

- API key is required for image generation.
- Free API plans may have rate limits.
- Ensure the `static/` folder exists before running.

---

##  Future Improvements

- Weather-based outfit suggestions
- Color coordination logic
- User login & saved outfits
- Cloud deployment (Render / Railway)
- Advanced AI styling engine

---

## Author

Developed as a full-stack AI fashion recommendation project using Flask.
