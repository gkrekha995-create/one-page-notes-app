# One-Page Notes App

A beginner-friendly notes application built with Python, Flask, SQLite, HTML, CSS and JavaScript.

## Features
- Save notes using `POST /notes`.
- Retrieve all notes using `GET /notes`.
- Store notes in a SQLite database so they remain after the server restarts.
- Display newest notes first without reloading the page.
- Reject empty notes on the server and in the browser.

## Requirements
- Python 3.10 or newer
- Visual Studio Code (or another code editor)

## Setup and run

1. Open this project folder in VS Code.
2. Open the VS Code terminal (`Terminal` > `New Terminal`).
3. Create a virtual environment:

   **Windows**
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

4. Install Flask:
   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Start the app:
   ```powershell
   python app.py
   ```

6. Open http://127.0.0.1:5000 in your browser.

The `notes.db` file is created automatically when the app starts. Do not upload this database file to GitHub; it is ignored by `.gitignore`.

## API
- `GET /notes` returns all saved notes as JSON.
- `POST /notes` accepts JSON such as `{"text":"My first note"}` and saves it.
- An empty note returns HTTP 400.

## Test persistence
Save a note, stop the server with `Ctrl+C`, start it again with `python app.py`, and refresh the browser. The saved note should still appear.

## GitHub submission
Create a **public** GitHub repository and upload the project files. Submit the repository URL on your internship dashboard. Add a screenshot of the running app to this README if your task reviewer requires it.
