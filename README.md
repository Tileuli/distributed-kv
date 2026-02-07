# Distributed Key–Value Storage System

This project implements a simple distributed key–value storage system using FastAPI.  
Multiple independent storage nodes hold replicated data, allowing reads and writes even if some nodes are down.

## Features

- Stores key–value pairs on multiple nodes
- Client writes to all nodes, reads from any node
- Handles node failures gracefully
- Simple REST API with `/put`, `/get`, and `/health` endpoints
- Runs multiple nodes locally on different ports

## Requirements

- Python 3.7+
- FastAPI, Uvicorn, Requests

## Setup

1. Create and activate a virtual environment
2. Install dependencies:


## Running

Install the requirements:

```bash
pip install -r requirements.txt
```

Start nodes (in separate terminals):

```bash
python server.py 5001
python server.py 5002
python server.py 5003
```

## Run client:


```bash
python client/client.py
```

---

## Testing

Stop one node (CTRL+C) and run the client again to confirm fault tolerance.


## API Endpoints

- `PUT /put` — store a key–value pair  
- `GET /get?key=KEY` — retrieve value by key  
- `GET /health` — check node status
