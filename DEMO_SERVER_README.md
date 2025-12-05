# Demo Portal Server

This is a mock Stalker Portal API server that serves only **Big Buck Bunny** as demo content. It's perfect for testing your app without needing access to a real IPTV portal.

## Quick Start

### 1. Start the Server

**Option A: Simple Start Script (Recommended)**
```bash
# Navigate to your project directory
cd /Users/pranavpatel/Desktop/Strimix

# Run the start script (automatically picks Python or Node.js)
./start-demo-server.sh
```

**Option B: Manual Start**
```bash
# Using Python 3 (pre-installed on macOS)
python3 demo-portal-server.py

# OR using Node.js (if installed)
node demo-portal-server.js
```

The server will start on `http://localhost:8080`

### 2. Add Portal to Your App

In your Strimix app, add a new portal with these credentials:

- **Portal URL**: `http://localhost:8080`
- **MAC Address**: `00:1A:79:00:00:01` (or any MAC address)
- **Model**: `MAG250`
- **Serial Number**: (leave default or empty)

### 3. Connect and Test

Connect to the portal and you'll see a full content library:
- ✅ **VOD Section**: 6 categories with 10 movies + 1 TV show
- ✅ **Movies**: Multiple Big Buck Bunny variations (2008-2022)
- ✅ **TV Shows**: Big Buck Bunny: The Series (2 seasons, 8 episodes each)
- ✅ **Live TV**: 8 channels across 6 genres
- ✅ **Playback**: Streams from a public test URL
- ❌ **Radio**: Empty (no stations)

## What's Included

The mock server implements these Stalker Portal API endpoints:

| Endpoint | Purpose | Response |
|----------|---------|----------|
| `handshake` | Authentication | Returns demo token |
| `get_profile` | STB Profile | Returns device info |
| `get_main_info` | Account Info | Returns demo account |
| `get_categories` | VOD Categories | Returns "Demo Movies" |
| `get_ordered_list` | VOD Items | Returns Big Buck Bunny |
| `create_link` | Playback URL | Returns streaming URL |
| `get_genres` | TV Genres | Returns empty array |
| `get_all_channels` | Live Channels | Returns empty array |

## Content Library

### 📁 Categories (6 total)
1. **Action & Adventure** - 2 movies
2. **Animation** - 5 movies
3. **Comedy** - 2 movies
4. **Family** - 4 movies
5. **Latest** - 3 movies
6. **TV Shows** - 1 series

### 🎬 Movies (10 total)
All movies use the same Big Buck Bunny stream but with different metadata:
- Big Buck Bunny (2008) - Original
- Big Buck Bunny: The Adventure Begins (2009)
- Big Buck Bunny: Forest Tales (2010)
- Big Buck Bunny: Winter Special (2011)
- Big Buck Bunny: The Revenge (2012)
- Big Buck Bunny: Summer Days (2013)
- Big Buck Bunny: Director's Cut (2015)
- Big Buck Bunny: Origins (2018)
- Big Buck Bunny: Remastered (2020)
- Big Buck Bunny: The Final Chapter (2022)

### 📺 TV Shows
- **Big Buck Bunny** (2021)
  - 2 Seasons
  - 8 Episodes per season
  - Each episode streams the same Big Buck Bunny content

### 📡 Live TV Channels (8 total)
Organized into 6 genres:
1. **Buck News Network** (News, Channel 1, HD)
2. **Bunny Sports Channel** (Sports, Channel 2, HD)
3. **Forest Entertainment** (Entertainment, Channel 3)
4. **Kids Bunny TV** (Kids, Channel 4, HD)
5. **Nature Documentary** (News, Channel 5, HD)
6. **Comedy Central Forest** (Entertainment, Channel 6)
7. **Movie Channel HD** (Movies, Channel 7, HD)
8. **Bunny Music TV** (Music, Channel 8, HD)

**TV Genres**: News, Sports, Entertainment, Kids, Movies, Music

### Technical Details
- **TMDB ID**: 10378 (special ID recognized by your app)
- **Stream URL**: Public HLS test stream
- **Duration**: ~10 minutes per video
- **Metadata**: Your app automatically fetches posters, ratings, and cast from TMDB

## Troubleshooting

### Server won't start
- Make sure Node.js is installed: `node --version`
- Check if port 8080 is available
- Try a different port by editing `const PORT = 8080;` in the server file

### App can't connect
- Make sure the server is running
- Use `http://localhost:8080` not `https://`
- If testing on a real device (not simulator), use your computer's IP address instead of `localhost`
  - Find your IP: `ifconfig | grep "inet "` (macOS/Linux) or `ipconfig` (Windows)
  - Use `http://YOUR_IP:8080` (e.g., `http://192.168.1.100:8080`)

### No video playback
- Big Buck Bunny uses a public test stream - it should work without any authentication
- Check your internet connection
- The stream URL is: `https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8`

## Customization

The demo server already includes **10 movies, 1 TV show, and 6 categories**. You can easily add more:

### Add More Movies

Edit `DEMO_MOVIES` array in `demo-portal-server.py` (or `.js`):

```python
DEMO_MOVIES.append({
    'id': '11',
    'name': 'Your Movie Title',
    'vodDescription': 'Movie description...',
    'is_movie': True,
    'time': '120',  # Duration in minutes
    'cmd': 'https://your-stream-url.m3u8',
    'year': '2024',
    'kinopoisk_id': '12345',  # Any TMDB ID
    'is_series': '0'
})
```

### Add Categories

Edit `DEMO_CATEGORIES` and `CATEGORY_CONTENT`:

```python
DEMO_CATEGORIES.append({'id': '7', 'title': 'Drama'})
CATEGORY_CONTENT['7'] = [DEMO_MOVIES[0], DEMO_MOVIES[5]]
```

### Change Port

Edit: `PORT = 8080` to use a different port.

### Add Live TV Channels

Modify the `get_all_channels` endpoint to return channel data instead of an empty structure.

## For App Store Demo

This demo server is perfect for:
- ✅ Creating App Store screenshots
- ✅ Testing app features without a real portal
- ✅ Demonstrating the app to users
- ✅ Development and debugging

## Note

This is a **mock server for testing only**. It does not:
- Require authentication (any MAC works)
- Store any data
- Provide real IPTV channels
- Require an actual Stalker Portal middleware

For production use, users need a real IPTV service provider with a Stalker Portal.
