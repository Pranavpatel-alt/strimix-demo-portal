# Strimix Demo Portal Server

A mock Stalker Portal API server for demonstrating the Strimix app without requiring a real IPTV subscription.

## 📦 Contents

This folder contains everything you need to run and deploy a demo IPTV portal:

- `demo-portal-server.py` - Python server (recommended)
- `demo-portal-server.js` - Node.js server (alternative)
- `start-demo-server.sh` - Quick start script
- `requirements.txt` - Python dependencies
- `Procfile` - Deployment configuration
- `railway.json` - Railway.app deployment config
- `DEMO_SERVER_README.md` - Detailed usage guide
- `DEPLOYMENT.md` - Cloud deployment instructions

## 🚀 Quick Start

### Run Locally

```bash
# Using the start script (auto-detects Python/Node)
./start-demo-server.sh

# Or run directly
python3 demo-portal-server.py
```

Server starts at `http://localhost:8080`

### Add to Strimix App

- **Portal URL**: `http://localhost:8080`
- **MAC**: `00:1A:79:00:00:01` (or any MAC)
- **Model**: `MAG250`

## 📚 Documentation

- **Usage Guide**: See `DEMO_SERVER_README.md`
- **Deployment**: See `DEPLOYMENT.md`

## 🎬 Content Library

- **10 Movies** - Big Buck Bunny variations (2008-2022)
- **1 TV Show** - 2 seasons, 8 episodes each
- **8 Live Channels** - Across 6 genres
- **6 VOD Categories** - Action, Animation, Comedy, Family, Latest, TV Shows

## 🌐 Deploy for App Store Review

See `DEPLOYMENT.md` for instructions on deploying to:
- Railway.app (recommended - free)
- Render.com (free)
- Fly.io (free)

## 📝 App Store Review Notes

When submitting to App Store, include these credentials in your review notes:

```
Demo Portal Credentials:
- Portal URL: https://your-deployed-url.com
- MAC Address: 00:1A:79:00:00:01
- Model: MAG250
- Serial: (leave default)

This demo portal serves test content (Big Buck Bunny)
for demonstration purposes only.
```

## 🔧 Requirements

- Python 3.6+ (for `.py` version)
- Node.js (for `.js` version)
- No external dependencies required

## 📖 More Info

All content streams from public test URLs and uses TMDB for metadata.
Perfect for creating App Store screenshots and demos!
