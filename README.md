# Scenic View App - Docker Learning Project

A beginner-friendly project to learn Docker by building a simple image voting app.

---

## What You'll Build

A web app where users:
1. Enter their username
2. Choose how many pictures to view (5-10)
3. Vote "Like" or "Dislike" on scenic images

**Two versions included:**
- **Basic** - Simple Flask app (great for learning Dockerfile basics)
- **With Redis** - Multi-container setup (learn Docker Compose)

---

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed
- Basic command line knowledge

---

## Quick Start

```bash
cd scenic-view-app

# Build and run (basic version)
docker build -t scenic-views .
docker run -p 5000:5000 scenic-views

# Open http://localhost:5000
```

---

## Step-by-Step Guide

### Part 1: Understanding the Files

```
scenic-view-app/
├── app.py              # Flask web application
├── requirements.txt    # Python packages needed
├── Dockerfile          # Instructions to build the image
├── templates/          # HTML pages
└── static/             # CSS styling
```

### Part 2: The Dockerfile Explained

Open `Dockerfile` and follow along:

```dockerfile
# 1. Start with Python installed
FROM python:3.11-slim

# 2. Create a working folder
WORKDIR /app

# 3. Copy the list of packages
COPY requirements.txt .

# 4. Install packages
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy your app code
COPY . .

# 6. Tell Docker which port the app uses
EXPOSE 5000

# 7. Command to start the app
CMD ["python", "app.py"]
```

### Part 3: Build Your First Image

Open a terminal in the `scenic-view-app` folder and run:

```bash
docker build -t scenic-views .
```

**What this does:**
- `docker build` = Create an image
- `-t scenic-views` = Name it "scenic-views"
- `.` = Look for Dockerfile in current folder

**You'll see Docker:**
1. Download Python base image
2. Create the /app folder
3. Install Flask and dependencies
4. Copy your code
5. Package everything into an image

### Part 4: Run Your Container

```bash
docker run -p 5000:5000 scenic-views
```

**What this does:**
- `docker run` = Start a container from an image
- `-p 5000:5000` = Connect your computer's port 5000 to the container's port 5000
- `scenic-views` = The image to run

**Open your browser:** http://localhost:5000

Press `Ctrl+C` to stop the container.

### Part 5: Run in Background (Optional)

```bash
# Run in background
docker run -d --name my-app -p 5000:5000 scenic-views

# Check it's running
docker ps

# View logs
docker logs my-app

# Stop it
docker stop my-app

# Remove it
docker rm my-app
```

---

## Advanced: Multi-Container with Redis

This version stores votes in a Redis database. You'll learn Docker Compose.

### Why Docker Compose?

When your app needs multiple services (web app + database), Docker Compose lets you:
- Define all services in one file
- Start everything with one command
- Services can talk to each other by name

### Part 1: Understanding docker-compose.yml

```yaml
services:
  web:
    build: .                    # Build from Dockerfile
    command: python app_with_redis.py
    ports:
      - "5000:5000"             # Expose port
    depends_on:
      - redis                   # Start redis first

  redis:
    image: redis:7-alpine       # Use pre-built Redis image
```

### Part 2: Run with Docker Compose

```bash
cd scenic-view-app

# Start both containers
docker-compose up -d --build

# Check they're running
docker-compose ps

# View logs
docker-compose logs

# Open http://localhost:5000
```

### Part 3: Test Data Persistence

1. Go to http://localhost:5000
2. Log in and vote on some pictures
3. Check stats at http://localhost:5000/stats
4. Stop and restart: `docker-compose down` then `docker-compose up -d`
5. Your votes are saved! (Redis persists data in a volume)

### Part 4: Stop Everything

```bash
# Stop containers (keeps data)
docker-compose down

# Stop and delete data
docker-compose down -v
```

---

## Useful Commands Cheat Sheet

### Docker Basics
| Command | What it does |
|---------|--------------|
| `docker build -t name .` | Build an image |
| `docker run -p 5000:5000 name` | Run a container |
| `docker ps` | List running containers |
| `docker ps -a` | List all containers |
| `docker stop name` | Stop a container |
| `docker rm name` | Remove a container |
| `docker images` | List images |
| `docker rmi name` | Remove an image |

### Docker Compose
| Command | What it does |
|---------|--------------|
| `docker-compose up` | Start all services |
| `docker-compose up -d` | Start in background |
| `docker-compose up --build` | Rebuild and start |
| `docker-compose down` | Stop all services |
| `docker-compose down -v` | Stop and remove volumes |
| `docker-compose ps` | List services |
| `docker-compose logs` | View all logs |

---

## Troubleshooting

**Port already in use?**
```bash
# Use a different port
docker run -p 8080:5000 scenic-views
# Then open http://localhost:8080
```

**Container won't start?**
```bash
# Check logs for errors
docker logs container-name
```

**Want to start fresh?**
```bash
# Remove all stopped containers
docker container prune

# Remove unused images
docker image prune
```

---

## What's Next?

Once comfortable, explore:
- `.dockerignore` - Exclude files from images (like .gitignore)
- `Dockerfile.prod` - Multi-stage builds for smaller images
- Docker volumes - Persist data between restarts
- Docker networks - Connect containers securely

---

## Project Files Reference

| File | Purpose |
|------|---------|
| `app.py` | Basic Flask app (no database) |
| `app_with_redis.py` | Flask app with Redis storage |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Basic image build instructions |
| `Dockerfile.prod` | Optimized production build |
| `docker-compose.yml` | Multi-container configuration |
| `.dockerignore` | Files to exclude from image |
