# College Helpdesk - AI Chatbot 🎓

An intelligent chatbot built with TensorFlow and Flask to assist students with college-related queries including admissions, courses, fees, scholarships, and more.

![Status](https://img.shields.io/badge/status-active-success.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)
![Flask](https://img.shields.io/badge/Flask-2.x-green.svg)

## 📋 Table of Contents
- [Features](#features)
- [AI Technology](#ai-technology)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Deployment Status](#deployment-status)
- [Customization](#customization)
- [Troubleshooting](#troubleshooting)
- [Technologies Used](#technologies-used)

## ✨ Features

- **Smart Intent Recognition** - Uses Neural Networks to understand user queries
- **Multi-topic Support** - Handles queries about:
  - 📝 Admission Process
  - 📅 Exam Schedules
  - 📚 Course Information
  - 💰 Fee Structure
  - 🎓 Scholarships
  - 📞 Contact Details
- **Modern UI** - Clean, responsive web interface with animations
- **Real-time Responses** - Instant AI-powered replies
- **Typing Animation** - Natural conversation feel
- **Quick Action Buttons** - Common queries accessible with one click
- **Offline Capable** - Runs locally without internet dependency

## 🤖 AI Technology

### Model Architecture
- **Framework**: TensorFlow + Keras
- **Type**: Custom-trained Sequential Neural Network
- **Approach**: Intent Classification with Bag-of-Words
- **NLP**: NLTK for tokenization and lemmatization

### How the AI Works
1. **Text Processing**: User input is tokenized and lemmatized
2. **Feature Extraction**: Converts text to numerical bag-of-words representation
3. **Intent Prediction**: Neural network classifies the query into predefined intents
4. **Response Selection**: Picks appropriate response from training data
5. **Threshold**: 25% confidence threshold for predictions

### Key Advantages
- ✅ **100% Free** - No API costs or subscriptions
- ✅ **Privacy-First** - All data stays on your machine
- ✅ **Fast** - Instant responses without network latency
- ✅ **Customizable** - Full control over training data and responses
- ✅ **Offline** - Works without internet connection

### Limitations
- Only responds to patterns defined in training data
- Cannot handle conversations outside trained intents
- Requires retraining to add new capabilities

## 📁 Project Structure

```
Ai_ChatBot_Campus/
├── app.py                 # Flask application server
├── run.py                 # Main entry point to start the server
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
│
├── src/
│   ├── chatbot.py        # AI chatbot logic and model loading
│   └── train.py          # Model training script
│
├── data/
│   └── intents.json      # Training data (patterns & responses)
│
├── models/
│   ├── chatbot_model.h5  # Trained neural network model
│   ├── words.pkl         # Vocabulary pickle file
│   └── classes.pkl       # Intent classes pickle file
│
├── templates/
│   └── index.html        # Web interface HTML
│
└── static/
    ├── style.css         # UI styles and animations
    └── script.js         # Frontend JavaScript logic
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project
```bash
cd c:\Learning\Chatbot\Ai_ChatBot_Campus
```

### Step 2: Install Dependencies
```bash
pip install flask tensorflow nltk numpy scikit-learn
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

### Step 3: Download NLTK Data (First Time Only)
```python
python -c "import nltk; nltk.download('punkt'); nltk.download('wordnet')"
```

### Step 4: Train the Model (If models folder is empty)
```bash
python src/train.py
```

## 💻 Usage

### Start the Chatbot
```bash
python run.py
```

The server will start at:
- **Local**: http://localhost:5000
- **Network**: http://127.0.0.1:5000
- **LAN Access**: http://192.168.1.35:5000 (your local IP)

### Test in Terminal (Optional)
```bash
python src/chatbot.py
```

### Stop the Server
Press `Ctrl + C` in the terminal

## 🔧 How It Works

### Training Process
1. Reads intents from `data/intents.json`
2. Tokenizes and lemmatizes all patterns
3. Creates bag-of-words representation
4. Trains neural network on pattern-intent mapping
5. Saves model and vocabulary files

### Inference Process
1. User sends message via web interface
2. Flask receives POST request at `/get` endpoint
3. Message is preprocessed (tokenization, lemmatization)
4. Converted to bag-of-words array
5. Neural network predicts intent with confidence score
6. If confidence > 25%, returns appropriate response
7. Response sent back to frontend with typing animation

### Windows Optimization
The chatbot includes specific optimizations for Windows:
- TensorFlow logging suppressed to avoid stdout errors
- Flask reloader disabled to prevent model reload issues
- Verbose prediction output disabled

## 🌐 Deployment Status

**Current Status**: **OFFLINE** (Local Development)

The chatbot currently runs only on your local machine. To make it accessible online:

### Deployment Options
1. **Render** (Recommended for beginners)
2. **Railway**
3. **PythonAnywhere**
4. **Google Cloud Run**
5. **AWS EC2**
6. **Heroku**

Contact the developers if you need help deploying online.

## 🎨 Customization

### Add New Intents
Edit `data/intents.json`:
```json
{
  "tag": "new_topic",
  "patterns": ["question pattern 1", "question pattern 2"],
  "responses": ["response 1", "response 2"]
}
```

Then retrain:
```bash
python src/train.py
```

### Modify UI
- **Colors/Styles**: Edit `static/style.css`
- **Layout**: Edit `templates/index.html`
- **Animations**: Modify `static/script.js`

### Change Port
Edit `run.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Change 5000 to 8080
```

## 🐛 Troubleshooting

### Error: "Model files not found"
```bash
python src/train.py
```

### Error: "Module not found"
```bash
pip install -r requirements.txt
```

### Error: "OSError: [Errno 22] Invalid argument"
This is fixed in the current version. Make sure you're using the latest code.

### Slow First Response
The model loads on first request. This is normal and only happens once per server start.

### Port Already in Use
```bash
# Kill the process using port 5000 or change the port in run.py
```

## 🛠 Technologies Used

### Backend
- **Python 3.11**
- **Flask** - Web framework
- **TensorFlow/Keras** - Neural network training and inference
- **NLTK** - Natural language processing
- **NumPy** - Numerical computations
- **scikit-learn** - Data preprocessing

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with animations and gradients
- **JavaScript (ES6)** - Interactive functionality
- **Fetch API** - Asynchronous communication

### AI/ML
- **Neural Network** - Sequential model with Dense layers
- **Bag of Words** - Feature extraction technique
- **Lemmatization** - Text normalization
- **Intent Classification** - Pattern matching approach

## 📝 Commands Reference

| Command | Description |
|---------|-------------|
| `python run.py` | Start the web server |
| `python src/train.py` | Train/retrain the AI model |
| `python src/chatbot.py` | Test chatbot in terminal |
| `pip install -r requirements.txt` | Install dependencies |
| `dir models` | Check if model files exist |

## 👨‍💻 Development

### File Modifications
- **Add new routes**: Edit `app.py`
- **Modify chatbot logic**: Edit `src/chatbot.py`
- **Change training parameters**: Edit `src/train.py`
- **Update UI**: Edit files in `templates/` and `static/`

### Testing
1. Make changes to code
2. Restart the server (Ctrl+C, then `python run.py`)
3. Clear browser cache if needed (Ctrl+Shift+R)

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and enhance this chatbot for your needs.

---

**Built with ❤️ for RNSIT College**

For questions or support, check the code comments or raise an issue.
