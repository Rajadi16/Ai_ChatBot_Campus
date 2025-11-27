"""
Mi Camp Chatbot - Website Launcher
Run this file to start the web application
"""

import os
import sys

def check_model_exists():
    """Check if model files exist"""
    model_path = 'models/chatbot_model.h5'
    words_path = 'models/words.pkl'
    classes_path = 'models/classes.pkl'

    if not os.path.exists(model_path) or not os.path.exists(words_path) or not os.path.exists(classes_path):
        print("\n⚠️  ERROR: Model files not found!")
        print("\nPlease train the model first by running:")
        print("   python src/train.py")
        print("\nThis will create the necessary AI model files.\n")
        return False
    return True

def main():
    print("=" * 60)
    print("College Helpdesk - AI Chatbot")
    print("=" * 60)

    if not check_model_exists():
        sys.exit(1)

    print("\n[OK] Model files found!")
    print("[OK] Starting web server...\n")

    # Import and run Flask app
    from app import app
    # Run without reloader to avoid TensorFlow stdout flush errors on Windows
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)

if __name__ == "__main__":
    main()
