# FastAPI Application - RGONHER Token & Checksum API

## Overview
This is a FastAPI web application that provides endpoints for:
- **Token Generation**: Generate random tokens using secure random bytes
- **Text Checksums**: Calculate SHA256 checksums for text input
- **Welcome Endpoint**: A greeting endpoint specifically for RGONHER

## Tech Stack
- Python 3.8+
- FastAPI (REST API framework)
- Uvicorn (ASGI server)
- Pydantic (data validation)
- Pytest (testing framework)

## Project Structure
```
.
├── main.py                 # FastAPI app with all endpoints
├── test_main.py           # Unit tests for functions and endpoints
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── DOCUMENTATION.md      # Additional documentation
└── static/               # Static files (CSS, HTML)
```

## Installation

### 1. Create and activate virtual environment (recommended)
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Install development dependencies (for testing)
```bash
pip install pytest
```

Or update `requirements.txt` to include:
```
pytest>=7.0.0
```

## Running the Application

### Start the FastAPI server with Uvicorn
```bash
uvicorn main:app --reload
```

**Options:**
- `--reload`: Enable auto-reload when code changes (development mode)
- `--host 0.0.0.0`: Listen on all network interfaces (default: 127.0.0.1)
- `--port 8000`: Specify the port (default: 8000)

**Example with custom host and port:**
```bash
uvicorn main:app --host 0.0.0.0 --port 8080 --reload
```

### Access the application
- **Interactive API documentation**: http://127.0.0.1:8000/docs
- **Alternative API documentation**: http://127.0.0.1:8000/redoc

## API Endpoints

### 1. Welcome Endpoint
**GET** `/`

Returns a welcome message for RGONHER.

**Response (200 OK):**
```json
{
  "message": "Welcome to RGONHER!"
}
```

**Example:**
```bash
curl http://127.0.0.1:8000/
```

---

### 2. Token Endpoint
**POST** `/token`

Generates a random token using secure random bytes encoded in base64.

**Response (200 OK):**
```json
{
  "token": "base64_encoded_random_bytes_here"
}
```

**Example:**
```bash
curl -X POST http://127.0.0.1:8000/token
```

---

### 3. Checksum Endpoint
**POST** `/checksum`

Calculates the SHA256 checksum of the provided text.

**Request Body:**
```json
{
  "text": "your text here"
}
```

**Response (200 OK):**
```json
{
  "checksum": "sha256_hash_in_hexadecimal"
}
```

**Example:**
```bash
curl -X POST http://127.0.0.1:8000/checksum \
  -H "Content-Type: application/json" \
  -d '{"text": "hello world"}'
```

## Running Tests

### Run all tests with Pytest
```bash
pytest test_main.py -v
```

**Options:**
- `-v`: Verbose output showing each test
- `-s`: Show print statements and logging
- `--tb=short`: Short traceback format for failures
- `-k pattern`: Run only tests matching the pattern

### Run specific test class
```bash
pytest test_main.py::TestChecksumEndpoint -v
```

### Run specific test function
```bash
pytest test_main.py::TestChecksumEndpoint::test_checksum_returns_200_status -v
```

### Example test run output:
```
test_main.py::TestGenerateFunction::test_generate_returns_string PASSED
test_main.py::TestGenerateFunction::test_generate_different_calls_produce_different_results PASSED
test_main.py::TestWelcomeEndpoint::test_welcome_returns_200_status PASSED
test_main.py::TestTokenEndpoint::test_token_returns_token_field PASSED
test_main.py::TestChecksumEndpoint::test_checksum_with_unicode_characters PASSED
...
======================== 20 passed in 0.45s ========================
```

## Test Coverage

The test suite includes:

- **TestGenerateFunction**: 4 tests
  - Validates return type, non-empty results, UTF-8 encoding, and uniqueness

- **TestWelcomeEndpoint**: 3 tests
  - HTTP status, JSON response, correct greeting message

- **TestTokenEndpoint**: 5 tests
  - HTTP status, JSON response, token field presence, non-empty tokens, uniqueness

- **TestChecksumEndpoint**: 9 tests
  - HTTP status, JSON response, checksum field, SHA256 validity
  - Different texts produce different checksums
  - Empty strings, special characters, Unicode handling
  - Input validation and error handling (422 for missing/invalid fields)

## Common Issues

### Import Error: "No module named 'fastapi'"
Make sure you've activated the virtual environment and installed dependencies:
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### Port 8000 Already in Use
Run the server on a different port:
```bash
uvicorn main:app --port 8080
```

### Reload Not Working
If `--reload` doesn't detect changes, restart the server or use:
```bash
uvicorn main:app --reload-delay 0.5
```

## Development Workflow

1. **Make changes** to `main.py`
2. **Run tests** to verify functionality:
   ```bash
   pytest test_main.py -v
   ```
3. **Start server** with auto-reload:
   ```bash
   uvicorn main:app --reload
   ```
4. **Test endpoints** via http://127.0.0.1:8000/docs

## Optional Enhancements
- Add more comprehensive error handling and logging
- Implement request/response logging middleware
- Add database integration for persistent storage
- Add Docker support (`Dockerfile` + `docker-compose.yml`)
- Add CI/CD workflow for automated testing
- Add API rate limiting and authentication
- Add more checksum algorithms (MD5, SHA1, SHA512)

## License
This project is provided as-is for learning and development purposes.

