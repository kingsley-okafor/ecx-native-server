# ECX Native Python HTTP Server

A lightweight native HTTP server built with Python's standard library (`http.server`) with custom path routing and zero external frameworks.

## Routes
| Method | Route | Status | Content-Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/` | `200 OK` | `text/html` | Welcome page |
| `GET` | `/about` | `200 OK` | `text/html` | About page |
| `GET` | `/api/health` | `200 OK` | `application/json` | Server health status |
| `GET` | `/*` (unmapped) | `404 Not Found` | `application/json` | Fallback error response |

## How to Run Locally
1. Make sure Python 3 is installed (`python3 --version`).
2. Start the server:
   ```bash
   python3 server.py