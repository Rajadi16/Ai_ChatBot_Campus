# Mi Camp - AI College Helpdesk Chatbot

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)
![Flask](https://img.shields.io/badge/Flask-2.x-green.svg)

An AI-powered chatbot for college students built with Python, NLTK, and TensorFlow.

## Features

Mi Camp provides 6 core services:

1. 🚨 **SOS Emergency** - Quick access to emergency contacts and security
2. 📚 **Peer-to-Peer Help** - Connect with students for academic help
3. 🗺️ **Campus Navigation** - Find buildings, departments, and facilities
4. 🔍 **Lost & Found** - Report and search for lost items
5. 🚗 **Ride Sharing** - Share or find rides with other students
6. 🍔 **Canteen Services** - View menu and order food

## Technology Stack

- **Python 3.8+**
- **NLTK** - Natural Language Processing
- **TensorFlow/Keras** - Deep Learning Model
- **scikit-learn** - Machine Learning
- **Flask** - Web Framework

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd Chatbot
```

2. Create virtual environment (recommended):
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Mac/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Training the Model

Before running the chatbot, train the model:

```bash
python src/train.py
```

This will:
- Process intents from `data/intents.json`
- Create training data
- Train the neural network
- Save model to `models/` directory

## Usage

### Command Line Interface:
```bash
python src/chatbot.py
```

### Web Interface:
```bash
python app.py
```
Then open http://127.0.0.1:5000 in your browser.

## Project Structure

```
Chatbot/
├── data/
│   └── intents.json          # Training data (intents & responses)
├── models/
│   ├── chatbot_model.h5      # Trained model
│   ├── words.pkl             # Vocabulary
│   └── classes.pkl           # Intent classes
├── src/
│   ├── train.py              # Model training script
│   └── chatbot.py            # Chatbot logic
├── static/
│   ├── style.css             # Web UI styles
│   └── script.js             # Frontend JavaScript
├── templates/
│   └── index.html            # Web interface
├── app.py                    # Flask application
└── requirements.txt          # Dependencies
```

## Assignment Details

- **Course**: BCS515B - Artificial Intelligence
- **Institution**: RNS Institute of Technology
- **Batch**: 2023-27
- **Semester**: 5th B

## Author

Made with ❤️ by AI Students at RNSIT
