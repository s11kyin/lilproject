# ============================================
# DOCKERFILE FOR SCENIC VIEWS APP
# ============================================

# 1. BASE IMAGE
# -------------
# Every Docker image starts FROM another image.
# We use official Python 3.11 with a slim (smaller) Debian base.
# Think of it as: "Start with a computer that has Python installed"
FROM python:3.11-slim

# 2. SET WORKING DIRECTORY
# ------------------------
# Creates /app folder inside the container and makes it the current directory.
# All following commands will run from here.
# Like doing: mkdir /app && cd /app
WORKDIR /app

# 3. COPY DEPENDENCIES FILE FIRST
# -------------------------------
# We copy requirements.txt separately (before other files).
# Why? Docker caches each layer. If requirements.txt hasn't changed,
# Docker skips reinstalling packages = faster builds!
COPY requirements.txt .

# 4. INSTALL PYTHON PACKAGES
# --------------------------
# RUN executes commands during the BUILD process.
# --no-cache-dir: Don't store pip's cache (keeps image smaller)
RUN pip install --no-cache-dir -r requirements.txt

# 5. COPY APPLICATION CODE
# ------------------------
# Copy everything else (app.py, templates/, static/) into /app
# The "." means "current directory" (which is /app due to WORKDIR)
COPY . .

# 6. EXPOSE PORT
# --------------
# Documents that the app listens on port 5000.
# This is informational - you still need -p flag when running.
EXPOSE 5000

# 7. STARTUP COMMAND
# ------------------
# CMD defines what runs when the container STARTS.
# This runs: python app.py
# The container stays alive as long as this process runs.
CMD ["python", "app.py"]
