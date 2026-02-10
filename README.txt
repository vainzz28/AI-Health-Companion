
AI_Health_Companion_Website - Dark Themed Functional Demo
--------------------------------------------------------
How to run locally (Windows):

1) Install Python 3.10+ and add to PATH.
2) Open Command Prompt in the folder where you extracted the site.
3) (Optional but recommended) create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate
4) Install dependencies:
   pip install flask pillow numpy
   (Optional for model or TTS) pip install tensorflow pyttsx3 SpeechRecognition
5) Run the backend (Flask):
   python app.py
6) Open your browser and go to http://127.0.0.1:5000/
7) Pages:
   - Home (index.html)
   - Analyze (analyze.html) -> upload an image and click Analyze (calls /analyze endpoint)
   - Chat (chat.html) -> type or click Speak to use browser speech recognition and chat (calls /chat)
   - Dashboard (dashboard.html) -> download logs as CSV
Notes:
- The AI model is optional. If you place a Keras model at model/breast_cancer_model.h5 and install TensorFlow, the analyze endpoint will use it.
- This demo is not a medical device. Use for demonstration only.
