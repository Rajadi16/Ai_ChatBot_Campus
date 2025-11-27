# Mi Camp Chatbot - Quick Start Guide

## Step 1: Install Dependencies

```bash
pip install numpy nltk scikit-learn tensorflow flask
```

## Step 2: Train the Model

```bash
python src/train.py
```

This will take 3-5 minutes. The model will be saved in the `models/` folder.

## Step 3: Run the Website

```bash
python run.py
```

Or directly:

```bash
python app.py
```

## Step 4: Open in Browser

Go to: **http://localhost:5000**

## Features You Can Try:

- "Emergency" or "SOS" - Get emergency contacts
- "Where is CSE department?" - Campus navigation
- "I need help with programming" - Peer-to-peer help
- "Show me today's menu" - Canteen menu
- "I lost my phone" - Lost and found
- "Need a ride" - Ride sharing

## Troubleshooting:

**Model not found error?**
- Make sure you ran `python src/train.py` first

**Port 5000 already in use?**
- Change port in app.py: `app.run(port=5001)`

**Import errors?**
- Install dependencies: `pip install -r requirements.txt`

Enjoy using Mi Camp! 🎓
