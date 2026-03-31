# Question Answering API

A RESTful API for extractive question answering built with **FastAPI** and **HuggingFace Transformers**, powered by the `distilbert-base-cased-distilled-squad` model.

---

## Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
  - [Run Locally](#run-locally)
  - [Run with Docker](#run-with-docker)
- [API Reference](#api-reference)
- [Testing](#testing)
- [Project Structure](#project-structure)

---

## Overview

This API takes a **question** and a **context** paragraph as input, then returns the most relevant answer extracted directly from the context — no answer generation, just extraction.

**Model used:** [`distilbert/distilbert-base-cased-distilled-squad`](https://huggingface.co/distilbert/distilbert-base-cased-distilled-squad)

> ⚠️ The model is trained primarily on English data (SQuAD dataset). Performance on non-English text (e.g., Vietnamese) may be limited.

---

## Tech Stack

| Technology | Version |
|---|---|
| Python | 3.10+ |
| FastAPI | latest |
| Transformers | 4.40.0 |
| PyTorch | latest |
| Uvicorn | latest |

---

## Getting Started

### Run Locally

**1. Clone the repository**

```bash
git clone <your-repo-url>
cd qa_api_project
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Start the server**

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

> 📦 The model (~260MB) will be downloaded automatically from HuggingFace Hub on first startup.

---

### Run with Docker

**1. Make sure Docker Desktop is running**

**2. Build the image**

```bash
docker build -t qa-api .
```

**3. Run the container**

```bash
docker run -p 8000:8000 qa-api
```

The API will be available at `http://localhost:8000`.

---

## API Reference

### `GET /`

Returns basic API info and available endpoints.

**Response:**
```json
{
  "message": "Question Answering API is ready",
  "model": "distilbert/distilbert-base-cased-distilled-squad",
  "endpoints": ["/health", "/predict"]
}
```

---

### `GET /health`

Health check endpoint to verify the model is loaded and ready.

**Response (healthy):**
```json
{ "status": "healthy" }
```

**Response (model not loaded):**
```json
{ "status": "unhealthy", "reason": "Model not loaded" }
```

---

### `POST /predict`

Performs extractive question answering on a given context.

**Request Body:**

| Field | Type | Description |
|---|---|---|
| `question` | `string` | The question to answer (min 2 chars) |
| `context` | `string` | The passage to extract the answer from (min 10 chars) |

**Example Request:**
```json
{
  "question": "Who founded Microsoft?",
  "context": "Microsoft was founded by Bill Gates and Paul Allen on April 4, 1975, to develop and sell BASIC interpreters for the Altair 8800."
}
```

**Example Response:**
```json
{
  "score": 0.9921,
  "start": 25,
  "end": 50,
  "answer": "Bill Gates and Paul Allen"
}
```

**Error Responses:**

| Status | Description |
|---|---|
| `400` | Question or context is empty/too short |
| `503` | Model has not been loaded yet |
| `500` | Internal prediction error |

---

## Testing

With the server running, execute the test script:

```bash
python test_api.py
```

This runs two test cases:
1. A Vietnamese-language question (limited accuracy expected)
2. An English question about Microsoft's founder

**Expected output:**
```
--- START TESTING API ---

Sending question: 'Thủ đô của Việt Nam là gì?'
=> ANSWER: Hà Nội
=> SCORE: 0.xxxx

Sending question: 'Who is the founder of Microsoft?'
=> ANSWER: Bill Gates and Paul Allen
=> SCORE: 0.xxxx
--- FINISHED ---
```

You can also explore the interactive API docs at:
- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

---

## Project Structure

```
qa_api_project/
├── main.py            # FastAPI application & model loading
├── test_api.py        # Manual API test script
├── requirements.txt   # Python dependencies
├── Dockerfile         # Docker image definition
├── .dockerignore      # Files excluded from Docker build
└── README.md          # Project documentation
```