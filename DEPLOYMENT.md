# Deploying Demo Portal for App Store Review

This guide explains how to deploy your demo portal server online so Apple reviewers can access it.

## Option 1: Railway.app (Recommended)

**Pros**: Free tier, easy setup, auto-deploys from Git, provides HTTPS
**Cons**: Requires GitHub account

### Steps:

1. **Create a GitHub repository** (if you don't have one):
   ```bash
   cd /Users/pranavpatel/Desktop/Strimix
   git init
   git add demo-portal-server.py requirements.txt Procfile railway.json .gitignore
   git commit -m "Add demo portal server"
   ```

2. **Push to GitHub**:
   ```bash
   # Create a new repository on GitHub first, then:
   git remote add origin https://github.com/YOUR_USERNAME/strimix-demo-portal.git
   git branch -M main
   git push -u origin main
   ```

3. **Deploy to Railway**:
   - Go to [railway.app](https://railway.app)
   - Click "Start a New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository
   - Railway will auto-detect and deploy!

4. **Get your URL**:
   - Click on your deployment
   - Go to "Settings" → "Networking"
   - Click "Generate Domain"
   - You'll get a URL like: `https://your-app.up.railway.app`

5. **Use in your app**:
   - Portal URL: `https://your-app.up.railway.app`
   - MAC: `00:1A:79:00:00:01`
   - Model: `MAG250`

---

## Option 2: Render.com

**Pros**: Free tier, easy setup, provides HTTPS
**Cons**: Slower cold starts on free tier

### Steps:

1. **Push to GitHub** (same as above)

2. **Deploy to Render**:
   - Go to [render.com](https://render.com)
   - Click "New" → "Web Service"
   - Connect your GitHub repository
   - Settings:
     - **Name**: strimix-demo-portal
     - **Environment**: Python 3
     - **Build Command**: (leave empty)
     - **Start Command**: `python3 demo-portal-server.py`
   - Click "Create Web Service"

3. **Get your URL**:
   - After deployment, you'll get: `https://strimix-demo-portal.onrender.com`

---

## Option 3: Fly.io

**Pros**: Free tier, fast, good performance
**Cons**: Requires CLI installation

### Steps:

1. **Install Fly CLI**:
   ```bash
   brew install flyctl
   ```

2. **Sign up and login**:
   ```bash
   fly auth signup
   # or
   fly auth login
   ```

3. **Create fly.toml**:
   ```toml
   app = "strimix-demo-portal"

   [build]

   [http_service]
     internal_port = 8080
     force_https = true
     auto_stop_machines = true
     auto_start_machines = true
     min_machines_running = 0

   [[vm]]
     cpu_kind = "shared"
     cpus = 1
     memory_mb = 256
   ```

4. **Deploy**:
   ```bash
   cd /Users/pranavpatel/Desktop/Strimix
   fly launch --no-deploy
   fly deploy
   ```

5. **Get your URL**:
   ```bash
   fly status
   # URL will be: https://strimix-demo-portal.fly.dev
   ```

---

## Option 4: Quick Tunnel (ngrok) - For Testing Only

**Pros**: Instant, no deployment needed
**Cons**: URL changes on restart, free tier has limits, not recommended for App Store review

```bash
# Install ngrok
brew install ngrok

# Start your local server
python3 demo-portal-server.py

# In another terminal, create tunnel
ngrok http 8080

# Use the HTTPS URL provided (e.g., https://abc123.ngrok.io)
```

⚠️ **Not recommended for App Store submission** - URL expires and changes

---

## For App Store Review Notes

Include this in your App Review Information:

```
Demo Portal Credentials:
- Portal URL: https://your-deployed-url.com
- MAC Address: 00:1A:79:00:00:01
- Model: MAG250
- Serial: (leave default)

This is a demo portal that serves test content (Big Buck Bunny)
for demonstration purposes only. All content streams from public
test URLs and does not require a real IPTV subscription.
```

---

## Recommended: Railway or Render

For App Store review, I recommend **Railway** or **Render** because:
- ✅ Free tier available
- ✅ Always-on (no cold starts on Railway)
- ✅ Provides stable HTTPS URL
- ✅ Easy to deploy and maintain
- ✅ Won't expire during review process

---

## Monitoring

Once deployed, you can monitor your server:
- Railway: Built-in logs and metrics
- Render: View logs in dashboard
- Fly.io: `fly logs`

The server will log all requests, so you can see when Apple reviewers are testing your app!
