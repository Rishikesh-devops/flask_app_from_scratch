from flask import Flask

# Step 1: Create a Flask app instance
app = Flask(__name__)

# Step 2: Define a route (URL path)
@app.route('/')
def home():
    return "Hello Rishikesh! 👋 This is your first Flask web app."

# Step 3: Run the app
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
