from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

# Create an instance of the FastAPI class
app = FastAPI()

# --- Mount the static directory ---
# This makes the 'static' folder available under the '/static' URL path
static_dir = Path(__file__).parent.parent / "static"
app.mount("/static", StaticFiles(directory=static_dir), name="static")
# --- End of mounting ---

# Define a route for the homepage ("/")
@app.get('/') # Use @app.get for GET requests in FastAPI
def read_root():
    # Construct the path to the templates directory relative to this file
    # Path(__file__).parent is 'app/', .parent again is 'my-ml-project/'
    # Then we go into 'templates/'
    html_content = (Path(__file__).parent.parent / "templates" / "index.html").read_text()
    return HTMLResponse(content=html_content, status_code=200)

# To run this app:
# 1. Navigate to your project root in the terminal.
# 2. Run the command: uvicorn app.main:app --reload