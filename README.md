# ShrinkIt - A FastAPI URL Shortener

This is a simple URL shortener application built with FastAPI.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd shrinkit
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv env
    source env/bin/activate  # On Windows, use `env\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

Run the application using Uvicorn:

```bash
uvicorn shrinkit:app --reload
```

The application will be available at `http://127.0.0.1:8000`.

## API Endpoints

*   `POST /shorten`: Creates a short URL. Requires a JSON payload with a `url` key.
    *   **Example Request:** `curl -X POST -H "Content-Type: application/json" -d '{"url": "https://www.google.com"}' http://127.0.0.1:8000/shorten`
*   `GET /{short_id}`: Redirects to the original URL.

## Interactive API Docs

FastAPI provides automatic interactive API documentation. Once the server is running, you can access it at:

*   **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
*   **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Running with Docker

To run the application using Docker, follow these steps:

1.  **Build the Docker image:**
    ```bash
    docker build -t shrinkit .
    ```

2.  **Run the Docker container:**
    ```bash
    docker run -p 8000:8000 shrinkit
    ```

The application will be available at `http://localhost:8000`.