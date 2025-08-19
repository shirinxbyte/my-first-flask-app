# My First Flask App

This is my first Flask application! It has basic routes and returns messages or JSON to the client.

## Features
- Basic route returning a message
- JSON response using `jsonify`
- Configurable environment for development

## How to Run

### 1. Install Flask
```bash

pip install flask
2. Set Environment Variables
Windows:

Copy
Edit
set FLASK_APP=app.py
set FLASK_ENV=development
flask run

macOS / Linux:


export FLASK_APP=app.py
export FLASK_ENV=development
flask run

3. Open in Browser
Go to http://localhost:5000 to see your app in action.

Example JSON Route
If your app has a JSON route like /json, you can access it and see:


{
  "message": "Hello, this is JSON!"
}
Notes
By default, Flask runs on port 5000

The app will automatically reload when you make changes if running in development mode
