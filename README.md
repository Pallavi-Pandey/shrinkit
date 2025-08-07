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

## Running with Docker Compose

To run the application and the PostgreSQL database together, use Docker Compose.

1.  **Build and start the services:**
    ```bash
    docker-compose up --build
    ```

This command will build the Docker image for the web application and start both the web and db services. The application will be available at `http://localhost:8000`.