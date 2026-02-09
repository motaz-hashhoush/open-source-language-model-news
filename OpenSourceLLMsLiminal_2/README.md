# Qwen Model API

Scalable FastAPI endpoint for Qwen language model.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and configure as needed

3. Run the server:
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Endpoints

- `GET /health` - Health check
- `GET /api/v1/Tags` - Chat with the model


## Scaling

- Use multiple workers with `--workers N`
- Deploy behind a load balancer (nginx, traefik)
- Use Redis for caching responses
- Consider GPU deployment for better performance
