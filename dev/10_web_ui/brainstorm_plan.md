# Brainstorm: Feature 10 - Web UI Overlay

## Objective
Provide a real-time web-based dashboard for scraper monitoring.

## Technical Strategy
- **Backend:** FastAPI + WebSockets.
- **Frontend:** Single HTML file using React via CDN + Tailwind + Bootstrap.
- **Integration:** 
  - Scraper sends JSON updates to a global FastAPI state.
  - FastAPI broadcasts state to all connected WebSocket clients.

## Challenges
- **Concurrency:** Running the web server without blocking the scraper.
- **Networking:** Accessing the Termux server from a local network.

# Plan: Feature 10 - Web UI

## Step 1: FastAPI Backend
- Create `web_server.py`.
- Define a WebSocket endpoint `/ws`.
- Define an API endpoint `/update` to receive data from the scraper.

## Step 2: Frontend
- Create `templates/index.html`.
- Use React to listen to WebSocket and update a table/summary grid.

## Step 3: Scraper Integration
- Update `ui.py` to optionally POST data to the local web server.
- Update `main.py` to start the server thread.

## Step 4: Verification
- Start scraper and open `http://localhost:8000`.
- Verify live updates.
