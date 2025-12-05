#!/usr/bin/env python3
"""
Demo Stalker Portal Mock Server (Python version)

This server mimics a Stalker Portal API and serves only Big Buck Bunny as demo content.

To run:
    python3 demo-portal-server.py

Server will start on http://localhost:8080
"""

import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from datetime import datetime

import os

PORT = int(os.environ.get('PORT', 8080))
DEMO_TOKEN = 'demo-token-12345'
BIG_BUCK_BUNNY_URL = 'https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8'

# Demo content - multiple variations of Big Buck Bunny with different metadata
DEMO_MOVIES = [
    {
        'id': '1',
        'name': 'Big Buck Bunny',
        'vodDescription': 'Big Buck Bunny is a 2008 animated short film featuring a large rabbit and three bullying rodents.',
        'screenshot_uri': '',
        'is_movie': True,
        'time': '10',
        'cmd': BIG_BUCK_BUNNY_URL,
        'year': '2008',
        'kinopoisk_id': '10378',
        'is_series': '0',
        'series': None,
        'rtsp_url': None
    },
    {
        'id': '2',
        'name': 'Big Buck Bunny: The Adventure Begins',
        'vodDescription': 'Join Buck on an epic adventure through the forest as he discovers the true meaning of friendship.',
        'screenshot_uri': '',
        'is_movie': True,
        'time': '10',
        'cmd': BIG_BUCK_BUNNY_URL,
        'year': '2009',
        'kinopoisk_id': '10378',
        'is_series': '0',
        'series': None,
        'rtsp_url': None
    },
    {
        'id': '3',
        'name': 'Big Buck Bunny: Forest Tales',
        'vodDescription': 'A heartwarming tale of a big rabbit living in the peaceful forest until mischievous rodents arrive.',
        'screenshot_uri': '',
        'is_movie': True,
        'time': '10',
        'cmd': BIG_BUCK_BUNNY_URL,
        'year': '2010',
        'kinopoisk_id': '10378',
        'is_series': '0',
        'series': None,
        'rtsp_url': None
    },
    {
        'id': '4',
        'name': 'Big Buck Bunny: Remastered',
        'vodDescription': 'Experience the classic Big Buck Bunny in stunning remastered quality with enhanced animation.',
        'screenshot_uri': '',
        'is_movie': True,
        'time': '10',
        'cmd': BIG_BUCK_BUNNY_URL,
        'year': '2020',
        'kinopoisk_id': '10378',
        'is_series': '0',
        'series': None,
        'rtsp_url': None
    },
    {
        'id': '5',
        'name': 'Big Buck Bunny: Director\'s Cut',
        'vodDescription': 'The definitive version with never-before-seen footage and director\'s commentary.',
        'screenshot_uri': '',
        'is_movie': True,
        'time': '10',
        'cmd': BIG_BUCK_BUNNY_URL,
        'year': '2015',
        'kinopoisk_id': '10378',
        'is_series': '0',
        'series': None,
        'rtsp_url': None
    },
    {
        'id': '6',
        'name': 'Big Buck Bunny: Winter Special',
        'vodDescription': 'Buck returns in this winter adventure filled with snow, fun, and heartwarming moments.',
        'screenshot_uri': '',
        'is_movie': True,
        'time': '10',
        'cmd': BIG_BUCK_BUNNY_URL,
        'year': '2011',
        'kinopoisk_id': '10378',
        'is_series': '0',
        'series': None,
        'rtsp_url': None
    },
    {
        'id': '7',
        'name': 'Big Buck Bunny: The Revenge',
        'vodDescription': 'The rodents are back and Buck must defend his home in this action-packed sequel.',
        'screenshot_uri': '',
        'is_movie': True,
        'time': '10',
        'cmd': BIG_BUCK_BUNNY_URL,
        'year': '2012',
        'kinopoisk_id': '10378',
        'is_series': '0',
        'series': None,
        'rtsp_url': None
    },
    {
        'id': '8',
        'name': 'Big Buck Bunny: Summer Days',
        'vodDescription': 'A lighthearted summer tale as Buck enjoys the sunny season with his forest friends.',
        'screenshot_uri': '',
        'is_movie': True,
        'time': '10',
        'cmd': BIG_BUCK_BUNNY_URL,
        'year': '2013',
        'kinopoisk_id': '10378',
        'is_series': '0',
        'series': None,
        'rtsp_url': None
    },
    {
        'id': '9',
        'name': 'Big Buck Bunny: Origins',
        'vodDescription': 'Discover how Buck became the beloved forest guardian in this origin story.',
        'screenshot_uri': '',
        'is_movie': True,
        'time': '10',
        'cmd': BIG_BUCK_BUNNY_URL,
        'year': '2018',
        'kinopoisk_id': '10378',
        'is_series': '0',
        'series': None,
        'rtsp_url': None
    },
    {
        'id': '10',
        'name': 'Big Buck Bunny: The Final Chapter',
        'vodDescription': 'The epic conclusion to Buck\'s adventures in the most ambitious chapter yet.',
        'screenshot_uri': '',
        'is_movie': True,
        'time': '10',
        'cmd': BIG_BUCK_BUNNY_URL,
        'year': '2022',
        'kinopoisk_id': '10378',
        'is_series': '0',
        'series': None,
        'rtsp_url': None
    }
]

# Demo TV Show - Big Buck Bunny Series
DEMO_TV_SHOW = {
    'id': '100',
    'name': 'Big Buck Bunny',
    'vodDescription': 'Follow Buck\'s daily adventures in the forest across multiple seasons and episodes.',
    'screenshot_uri': '',
    'is_movie': False,
    'time': '10',
    'cmd': BIG_BUCK_BUNNY_URL,
    'year': '2021',
    'kinopoisk_id': '10378',
    'is_series': '1',
    'series': [1, 2, 3, 4, 5, 6, 7, 8],  # 8 episodes
    'rtsp_url': BIG_BUCK_BUNNY_URL
}

# Categories for organizing content
DEMO_CATEGORIES = [
    {'id': '1', 'title': 'Action & Adventure'},
    {'id': '2', 'title': 'Animation'},
    {'id': '3', 'title': 'Comedy'},
    {'id': '4', 'title': 'Family'},
    {'id': '5', 'title': 'Latest'},
    {'id': '6', 'title': 'TV Shows'}
]

# Demo Live TV Channels
DEMO_CHANNELS = [
    {
        'id': '1',
        'name': 'Buck News Network',
        'number': '1',
        'cmd': BIG_BUCK_BUNNY_URL,
        'logo': '',
        'hd': '1',
        'tv_genre_id': '1',
        'archive': 0,
        'fav': 0,
        'open': 1
    },
    {
        'id': '2',
        'name': 'Bunny Sports Channel',
        'number': '2',
        'cmd': BIG_BUCK_BUNNY_URL,
        'logo': '',
        'hd': '1',
        'tv_genre_id': '2',
        'archive': 0,
        'fav': 0,
        'open': 1
    },
    {
        'id': '3',
        'name': 'Forest Entertainment',
        'number': '3',
        'cmd': BIG_BUCK_BUNNY_URL,
        'logo': '',
        'hd': '0',
        'tv_genre_id': '3',
        'archive': 0,
        'fav': 0,
        'open': 1
    },
    {
        'id': '4',
        'name': 'Kids Bunny TV',
        'number': '4',
        'cmd': BIG_BUCK_BUNNY_URL,
        'logo': '',
        'hd': '1',
        'tv_genre_id': '4',
        'archive': 0,
        'fav': 0,
        'open': 1
    },
    {
        'id': '5',
        'name': 'Nature Documentary',
        'number': '5',
        'cmd': BIG_BUCK_BUNNY_URL,
        'logo': '',
        'hd': '1',
        'tv_genre_id': '1',
        'archive': 0,
        'fav': 0,
        'open': 1
    },
    {
        'id': '6',
        'name': 'Comedy Central Forest',
        'number': '6',
        'cmd': BIG_BUCK_BUNNY_URL,
        'logo': '',
        'hd': '0',
        'tv_genre_id': '3',
        'archive': 0,
        'fav': 0,
        'open': 1
    },
    {
        'id': '7',
        'name': 'Movie Channel HD',
        'number': '7',
        'cmd': BIG_BUCK_BUNNY_URL,
        'logo': '',
        'hd': '1',
        'tv_genre_id': '5',
        'archive': 0,
        'fav': 0,
        'open': 1
    },
    {
        'id': '8',
        'name': 'Bunny Music TV',
        'number': '8',
        'cmd': BIG_BUCK_BUNNY_URL,
        'logo': '',
        'hd': '1',
        'tv_genre_id': '6',
        'archive': 0,
        'fav': 0,
        'open': 1
    }
]

# Demo TV Genres
DEMO_TV_GENRES = [
    {'id': '1', 'title': 'News', 'number': '1'},
    {'id': '2', 'title': 'Sports', 'number': '2'},
    {'id': '3', 'title': 'Entertainment', 'number': '3'},
    {'id': '4', 'title': 'Kids', 'number': '4'},
    {'id': '5', 'title': 'Movies', 'number': '5'},
    {'id': '6', 'title': 'Music', 'number': '6'}
]

# Map categories to content
CATEGORY_CONTENT = {
    '1': [DEMO_MOVIES[6], DEMO_MOVIES[9]],  # Action: Revenge, Final Chapter
    '2': DEMO_MOVIES[0:5],  # Animation: First 5 movies
    '3': [DEMO_MOVIES[1], DEMO_MOVIES[7]],  # Comedy: Adventure, Summer Days
    '4': DEMO_MOVIES[0:4],  # Family: First 4 movies
    '5': [DEMO_MOVIES[9], DEMO_MOVIES[3], DEMO_MOVIES[8]],  # New: Latest releases
    '6': [DEMO_TV_SHOW]  # TV Shows
}


class DemoPortalHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        """Custom log format"""
        print(f"[{datetime.now().isoformat()}] {args[0]}")

    def do_OPTIONS(self):
        """Handle CORS preflight"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization, Cookie')
        self.end_headers()

    def do_GET(self):
        """Handle GET requests"""
        # Parse URL and query parameters
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)

        # Extract action and type (query params are lists, so get first item)
        action = query.get('action', [''])[0]
        req_type = query.get('type', [''])[0]

        print(f"  -> Action: {action}, Type: {req_type}")

        # Route based on type and action

        # 1. Handshake - return token
        if req_type == 'stb' and action == 'handshake':
            print('  -> Handshake request')
            self.send_js_response({'token': DEMO_TOKEN})
            return

        # 2. STB Profile
        if req_type == 'stb' and action == 'get_profile':
            print('  -> Get profile request')
            self.send_js_response({
                'id': '1',
                'stb_type': 'MAG250',
                'mac': '00:1A:79:00:00:01',
                'status': '1'
            })
            return

        # 3. Account Info
        if req_type == 'account_info' and action == 'get_main_info':
            print('  -> Get account info request')
            self.send_js_response({
                'mac': '00:1A:79:00:00:01',
                'end_date': '2099-12-31 23:59:59',
                'tariff_plan': 'Demo Plan'
            })
            return

        # 4. Live TV Channels - return demo channels
        if req_type == 'itv' and action == 'get_all_channels':
            print(f'  -> Get all channels request (returning {len(DEMO_CHANNELS)} channels)')
            self.send_direct_response({
                'total_items': len(DEMO_CHANNELS),
                'max_page_items': 14,
                'selected_item': 0,
                'cur_page': 1,
                'data': DEMO_CHANNELS
            })
            return

        # 5. TV Genres - return demo genres
        if req_type == 'itv' and action == 'get_genres':
            print(f'  -> Get TV genres request (returning {len(DEMO_TV_GENRES)} genres)')
            self.send_direct_response(DEMO_TV_GENRES)
            return

        # 6. VOD Categories - return all categories
        if req_type == 'vod' and action == 'get_categories':
            print('  -> Get VOD categories request')
            self.send_direct_response(DEMO_CATEGORIES)
            return

        # 7. VOD List - return content based on category
        if req_type == 'vod' and action == 'get_ordered_list':
            print('  -> Get VOD ordered list request')

            # Check if this is a season_id or episode_id request (for TV shows)
            if 'season_id' in query:
                season_id = query.get('season_id', [''])[0]
                print(f'  -> Requesting season {season_id} episodes')
                # Return episodes for the season
                episodes = []
                for i in range(1, 9):  # 8 episodes per season
                    episodes.append({
                        'id': f'ep-{season_id}-{i}',
                        'name': f'Episode {i}',
                        'series_number': str(i)
                    })
                self.send_direct_response({
                    'total_items': str(len(episodes)),
                    'max_page_items': 14,
                    'selected_item': 0,
                    'cur_page': 1,
                    'data': episodes
                })
                return

            # Check if this is a movie_id detail request or a file list request
            if 'movie_id' in query:
                movie_id = query.get('movie_id', [''])[0]
                print(f'  -> Requesting files for movie_id {movie_id}')

                # Check if this is a TV show requesting seasons
                if movie_id == '100':  # TV Show
                    # Return 2 seasons
                    self.send_direct_response({
                        'total_items': '2',
                        'max_page_items': 14,
                        'selected_item': 0,
                        'cur_page': 1,
                        'data': [
                            {'id': '1', 'name': 'Season 1'},
                            {'id': '2', 'name': 'Season 2'}
                        ]
                    })
                else:
                    # Return file list for movie playback
                    self.send_direct_response({
                        'total_items': '1',
                        'max_page_items': 14,
                        'selected_item': 0,
                        'cur_page': 1,
                        'data': [{
                            'id': movie_id,
                            'name': f'file_{movie_id}.mpg',
                            'tmp': '0',
                            'path': f'/media/file_{movie_id}.mpg'
                        }]
                    })
            else:
                # Return content list based on category filter
                category_id = query.get('category', ['0'])[0]
                print(f'  -> Category filter: {category_id}')

                # Get content for this category (default to all movies if category not found)
                if category_id in CATEGORY_CONTENT:
                    content = CATEGORY_CONTENT[category_id]
                elif category_id == '0':  # All categories
                    content = DEMO_MOVIES + [DEMO_TV_SHOW]
                else:
                    content = DEMO_MOVIES[:5]  # Default to first 5 movies

                self.send_direct_response({
                    'total_items': str(len(content)),
                    'max_page_items': 14,
                    'selected_item': 0,
                    'cur_page': 1,
                    'data': content
                })
            return

        # 8. Create Link - return playback URL
        if action == 'create_link':
            print('  -> Create link request')
            self.send_js_response({
                'cmd': BIG_BUCK_BUNNY_URL
            })
            return

        # 9. Radio - return empty
        if req_type == 'radio' and action == 'get_ordered_list':
            print('  -> Get radio list request (returning empty)')
            self.send_direct_response({
                'total_items': '0',
                'max_page_items': 14,
                'selected_item': 0,
                'cur_page': 1,
                'data': []
            })
            return

        # Default 404
        print('  -> Unhandled request')
        self.send_response(404)
        self.send_header('Content-Type', 'text/plain')
        self.end_headers()
        self.wfile.write(b'Not found')

    def send_js_response(self, data, status_code=200):
        """Send JSON response wrapped in {"js": ...}"""
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization, Cookie')
        self.end_headers()
        response = json.dumps({'js': data})
        self.wfile.write(response.encode('utf-8'))

    def send_direct_response(self, data, status_code=200):
        """Send direct JSON response (unwrapped)"""
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization, Cookie')
        self.end_headers()
        response = json.dumps(data)
        self.wfile.write(response.encode('utf-8'))


def run_server():
    server_address = ('', PORT)
    httpd = HTTPServer(server_address, DemoPortalHandler)

    print('========================================')
    print('Demo Stalker Portal Mock Server')
    print('========================================')
    print(f'Server running at http://localhost:{PORT}')
    print('')
    print('Add this portal to your app:')
    print(f'  URL: http://localhost:{PORT}')
    print('  MAC: 00:1A:79:00:00:01 (or any MAC)')
    print('  Model: MAG250')
    print('  Serial: (leave default)')
    print('')
    print('Content Library:')
    print('  📁 6 VOD Categories')
    print('  🎬 10 Movies')
    print('  📺 1 TV Show (2 seasons, 8 episodes each)')
    print('  📡 8 Live TV Channels')
    print('  🎭 6 TV Genres')
    print('  📻 No Radio Stations')
    print('')
    print('Categories:')
    print('  • Action & Adventure')
    print('  • Animation')
    print('  • Comedy')
    print('  • Family')
    print('  • Latest')
    print('  • TV Shows')
    print('========================================')
    print('')

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\n\nServer stopped.')
        httpd.shutdown()


if __name__ == '__main__':
    run_server()
