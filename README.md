# Simple Flask App for Coolify

A basic Flask application ready for deployment on Coolify.

## Features
- Simple homepage with a welcome message
- Status API endpoint at `/api/status`
- Containerized with Docker
- Ready for deployment on Coolify

## Local Development

### Prerequisites
- Python 3.9+
- Docker and Docker Compose (optional)

### Running with Python
1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   flask run --host=0.0.0.0 --port=5000
   ```
4. Open http://localhost:5000 in your browser

### Running with Docker
1. Build and run the container:
   ```bash
   docker-compose up --build
   ```
2. Open http://localhost:5000 in your browser

## Deployment to Coolify

1. Push this repository to GitHub/GitLab
2. In Coolify, click "Add New Resource"
3. Select "Application"
4. Choose your Git provider and repository
5. Configure the following settings:
   - Root directory: `/`
   - Build method: `Dockerfile`
   - Port: `5000`
6. Click "Deploy"

## API Endpoints
- `GET /` - Homepage
- `GET /api/status` - API status check

## License
MIT
