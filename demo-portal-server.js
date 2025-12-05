#!/usr/bin/env node
/**
 * Demo Stalker Portal Mock Server
 *
 * This server mimics a Stalker Portal API and serves only Big Buck Bunny as demo content.
 *
 * To run:
 * 1. Install Node.js (if not already installed)
 * 2. Run: node demo-portal-server.js
 * 3. Server will start on http://localhost:8080
 * 4. In your app, add portal with URL: http://localhost:8080
 *    - MAC: 00:1A:79:00:00:01 (or any MAC)
 *    - Model: MAG250
 */

const http = require('http');
const url = require('url');

const PORT = 8080;
const DEMO_TOKEN = 'demo-token-12345';
const BIG_BUCK_BUNNY_URL = 'https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8';

// Demo content - multiple variations of Big Buck Bunny
const DEMO_MOVIES = [
    {
        id: '1',
        name: 'Big Buck Bunny',
        vodDescription: 'Big Buck Bunny is a 2008 animated short film featuring a large rabbit and three bullying rodents.',
        screenshot_uri: '',
        is_movie: true,
        time: '10',
        cmd: BIG_BUCK_BUNNY_URL,
        year: '2008',
        kinopoisk_id: '10378',
        is_series: '0',
        series: null,
        rtsp_url: null
    },
    {
        id: '2',
        name: 'Big Buck Bunny: The Adventure Begins',
        vodDescription: 'Join Buck on an epic adventure through the forest as he discovers the true meaning of friendship.',
        screenshot_uri: '',
        is_movie: true,
        time: '10',
        cmd: BIG_BUCK_BUNNY_URL,
        year: '2009',
        kinopoisk_id: '10378',
        is_series: '0',
        series: null,
        rtsp_url: null
    },
    {
        id: '3',
        name: 'Big Buck Bunny: Forest Tales',
        vodDescription: 'A heartwarming tale of a big rabbit living in the peaceful forest until mischievous rodents arrive.',
        screenshot_uri: '',
        is_movie: true,
        time: '10',
        cmd: BIG_BUCK_BUNNY_URL,
        year: '2010',
        kinopoisk_id: '10378',
        is_series: '0',
        series: null,
        rtsp_url: null
    },
    {
        id: '4',
        name: 'Big Buck Bunny: Remastered',
        vodDescription: 'Experience the classic Big Buck Bunny in stunning remastered quality with enhanced animation.',
        screenshot_uri: '',
        is_movie: true,
        time: '10',
        cmd: BIG_BUCK_BUNNY_URL,
        year: '2020',
        kinopoisk_id: '10378',
        is_series: '0',
        series: null,
        rtsp_url: null
    },
    {
        id: '5',
        name: 'Big Buck Bunny: Director\'s Cut',
        vodDescription: 'The definitive version with never-before-seen footage and director\'s commentary.',
        screenshot_uri: '',
        is_movie: true,
        time: '10',
        cmd: BIG_BUCK_BUNNY_URL,
        year: '2015',
        kinopoisk_id: '10378',
        is_series: '0',
        series: null,
        rtsp_url: null
    },
    {
        id: '6',
        name: 'Big Buck Bunny: Winter Special',
        vodDescription: 'Buck returns in this winter adventure filled with snow, fun, and heartwarming moments.',
        screenshot_uri: '',
        is_movie: true,
        time: '10',
        cmd: BIG_BUCK_BUNNY_URL,
        year: '2011',
        kinopoisk_id: '10378',
        is_series: '0',
        series: null,
        rtsp_url: null
    },
    {
        id: '7',
        name: 'Big Buck Bunny: The Revenge',
        vodDescription: 'The rodents are back and Buck must defend his home in this action-packed sequel.',
        screenshot_uri: '',
        is_movie: true,
        time: '10',
        cmd: BIG_BUCK_BUNNY_URL,
        year: '2012',
        kinopoisk_id: '10378',
        is_series: '0',
        series: null,
        rtsp_url: null
    },
    {
        id: '8',
        name: 'Big Buck Bunny: Summer Days',
        vodDescription: 'A lighthearted summer tale as Buck enjoys the sunny season with his forest friends.',
        screenshot_uri: '',
        is_movie: true,
        time: '10',
        cmd: BIG_BUCK_BUNNY_URL,
        year: '2013',
        kinopoisk_id: '10378',
        is_series: '0',
        series: null,
        rtsp_url: null
    },
    {
        id: '9',
        name: 'Big Buck Bunny: Origins',
        vodDescription: 'Discover how Buck became the beloved forest guardian in this origin story.',
        screenshot_uri: '',
        is_movie: true,
        time: '10',
        cmd: BIG_BUCK_BUNNY_URL,
        year: '2018',
        kinopoisk_id: '10378',
        is_series: '0',
        series: null,
        rtsp_url: null
    },
    {
        id: '10',
        name: 'Big Buck Bunny: The Final Chapter',
        vodDescription: 'The epic conclusion to Buck\'s adventures in the most ambitious chapter yet.',
        screenshot_uri: '',
        is_movie: true,
        time: '10',
        cmd: BIG_BUCK_BUNNY_URL,
        year: '2022',
        kinopoisk_id: '10378',
        is_series: '0',
        series: null,
        rtsp_url: null
    }
];

// Demo TV Show
const DEMO_TV_SHOW = {
    id: '100',
    name: 'Big Buck Bunny',
    vodDescription: 'Follow Buck\'s daily adventures in the forest across multiple seasons and episodes.',
    screenshot_uri: '',
    is_movie: false,
    time: '10',
    cmd: BIG_BUCK_BUNNY_URL,
    year: '2021',
    kinopoisk_id: '10378',
    is_series: '1',
    series: [1, 2, 3, 4, 5, 6, 7, 8],
    rtsp_url: BIG_BUCK_BUNNY_URL
};

// Categories
const DEMO_CATEGORIES = [
    { id: '1', title: 'Action & Adventure' },
    { id: '2', title: 'Animation' },
    { id: '3', title: 'Comedy' },
    { id: '4', title: 'Family' },
    { id: '5', title: 'Latest' },
    { id: '6', title: 'TV Shows' }
];

// Demo Live TV Channels
const DEMO_CHANNELS = [
    {
        id: '1',
        name: 'Buck News Network',
        number: '1',
        cmd: BIG_BUCK_BUNNY_URL,
        logo: '',
        hd: '1',
        tv_genre_id: '1',
        archive: 0,
        fav: 0,
        open: 1
    },
    {
        id: '2',
        name: 'Bunny Sports Channel',
        number: '2',
        cmd: BIG_BUCK_BUNNY_URL,
        logo: '',
        hd: '1',
        tv_genre_id: '2',
        archive: 0,
        fav: 0,
        open: 1
    },
    {
        id: '3',
        name: 'Forest Entertainment',
        number: '3',
        cmd: BIG_BUCK_BUNNY_URL,
        logo: '',
        hd: '0',
        tv_genre_id: '3',
        archive: 0,
        fav: 0,
        open: 1
    },
    {
        id: '4',
        name: 'Kids Bunny TV',
        number: '4',
        cmd: BIG_BUCK_BUNNY_URL,
        logo: '',
        hd: '1',
        tv_genre_id: '4',
        archive: 0,
        fav: 0,
        open: 1
    },
    {
        id: '5',
        name: 'Nature Documentary',
        number: '5',
        cmd: BIG_BUCK_BUNNY_URL,
        logo: '',
        hd: '1',
        tv_genre_id: '1',
        archive: 0,
        fav: 0,
        open: 1
    },
    {
        id: '6',
        name: 'Comedy Central Forest',
        number: '6',
        cmd: BIG_BUCK_BUNNY_URL,
        logo: '',
        hd: '0',
        tv_genre_id: '3',
        archive: 0,
        fav: 0,
        open: 1
    },
    {
        id: '7',
        name: 'Movie Channel HD',
        number: '7',
        cmd: BIG_BUCK_BUNNY_URL,
        logo: '',
        hd: '1',
        tv_genre_id: '5',
        archive: 0,
        fav: 0,
        open: 1
    },
    {
        id: '8',
        name: 'Bunny Music TV',
        number: '8',
        cmd: BIG_BUCK_BUNNY_URL,
        logo: '',
        hd: '1',
        tv_genre_id: '6',
        archive: 0,
        fav: 0,
        open: 1
    }
];

// Demo TV Genres
const DEMO_TV_GENRES = [
    { id: '1', title: 'News', number: '1' },
    { id: '2', title: 'Sports', number: '2' },
    { id: '3', title: 'Entertainment', number: '3' },
    { id: '4', title: 'Kids', number: '4' },
    { id: '5', title: 'Movies', number: '5' },
    { id: '6', title: 'Music', number: '6' }
];

// Category content mapping
const CATEGORY_CONTENT = {
    '1': [DEMO_MOVIES[6], DEMO_MOVIES[9]],
    '2': DEMO_MOVIES.slice(0, 5),
    '3': [DEMO_MOVIES[1], DEMO_MOVIES[7]],
    '4': DEMO_MOVIES.slice(0, 4),
    '5': [DEMO_MOVIES[9], DEMO_MOVIES[3], DEMO_MOVIES[8]],
    '6': [DEMO_TV_SHOW]
};

// Helper to send JSON response wrapped in {"js": ...}
function sendJsResponse(res, data, statusCode = 200) {
    res.writeHead(statusCode, {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
        'Access-Control-Allow-Headers': 'Content-Type, Authorization, Cookie'
    });
    res.end(JSON.stringify({ js: data }));
}

// Helper to send direct JSON response (unwrapped)
function sendDirectResponse(res, data, statusCode = 200) {
    res.writeHead(statusCode, {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
        'Access-Control-Allow-Headers': 'Content-Type, Authorization, Cookie'
    });
    res.end(JSON.stringify(data));
}

// Parse query parameters
function getQueryParams(reqUrl) {
    const parsed = url.parse(reqUrl, true);
    return parsed.query;
}

// Main request handler
const server = http.createServer((req, res) => {
    const reqUrl = req.url;
    const query = getQueryParams(reqUrl);

    console.log(`[${new Date().toISOString()}] ${req.method} ${reqUrl}`);

    // Handle OPTIONS for CORS preflight
    if (req.method === 'OPTIONS') {
        res.writeHead(200, {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type, Authorization, Cookie'
        });
        res.end();
        return;
    }

    // Parse the action from query
    const action = query.action;
    const type = query.type;

    // Route based on type and action

    // 1. Handshake - return token
    if (type === 'stb' && action === 'handshake') {
        console.log('  -> Handshake request');
        sendJsResponse(res, { token: DEMO_TOKEN });
        return;
    }

    // 2. STB Profile
    if (type === 'stb' && action === 'get_profile') {
        console.log('  -> Get profile request');
        sendJsResponse(res, {
            id: '1',
            stb_type: 'MAG250',
            mac: '00:1A:79:00:00:01',
            status: '1'
        });
        return;
    }

    // 3. Account Info
    if (type === 'account_info' && action === 'get_main_info') {
        console.log('  -> Get account info request');
        sendJsResponse(res, {
            mac: '00:1A:79:00:00:01',
            end_date: '2099-12-31 23:59:59',
            tariff_plan: 'Demo Plan'
        });
        return;
    }

    // 4. Live TV Channels - return demo channels
    if (type === 'itv' && action === 'get_all_channels') {
        console.log(`  -> Get all channels request (returning ${DEMO_CHANNELS.length} channels)`);
        sendDirectResponse(res, {
            total_items: DEMO_CHANNELS.length,
            max_page_items: 14,
            selected_item: 0,
            cur_page: 1,
            data: DEMO_CHANNELS
        });
        return;
    }

    // 5. TV Genres - return demo genres
    if (type === 'itv' && action === 'get_genres') {
        console.log(`  -> Get TV genres request (returning ${DEMO_TV_GENRES.length} genres)`);
        sendDirectResponse(res, DEMO_TV_GENRES);
        return;
    }

    // 6. VOD Categories - return all categories
    if (type === 'vod' && action === 'get_categories') {
        console.log('  -> Get VOD categories request');
        sendDirectResponse(res, DEMO_CATEGORIES);
        return;
    }

    // 7. VOD List - return content based on category
    if (type === 'vod' && action === 'get_ordered_list') {
        console.log('  -> Get VOD ordered list request');

        // Check if this is a season_id request (for TV shows)
        if (query.season_id) {
            const seasonId = query.season_id;
            console.log(`  -> Requesting season ${seasonId} episodes`);
            const episodes = [];
            for (let i = 1; i <= 8; i++) {
                episodes.push({
                    id: `ep-${seasonId}-${i}`,
                    name: `Episode ${i}`,
                    series_number: String(i)
                });
            }
            sendDirectResponse(res, {
                total_items: String(episodes.length),
                max_page_items: 14,
                selected_item: 0,
                cur_page: 1,
                data: episodes
            });
            return;
        }

        // Check if this is a movie_id detail request or a file list request
        if (query.movie_id) {
            const movieId = query.movie_id;
            console.log(`  -> Requesting files for movie_id ${movieId}`);

            // Check if this is a TV show requesting seasons
            if (movieId === '100') {
                sendDirectResponse(res, {
                    total_items: '2',
                    max_page_items: 14,
                    selected_item: 0,
                    cur_page: 1,
                    data: [
                        { id: '1', name: 'Season 1' },
                        { id: '2', name: 'Season 2' }
                    ]
                });
            } else {
                // Return file list for movie playback
                sendDirectResponse(res, {
                    total_items: '1',
                    max_page_items: 14,
                    selected_item: 0,
                    cur_page: 1,
                    data: [{
                        id: movieId,
                        name: `file_${movieId}.mpg`,
                        tmp: '0',
                        path: `/media/file_${movieId}.mpg`
                    }]
                });
            }
        } else {
            // Return content list based on category filter
            const categoryId = query.category || '0';
            console.log(`  -> Category filter: ${categoryId}`);

            let content;
            if (CATEGORY_CONTENT[categoryId]) {
                content = CATEGORY_CONTENT[categoryId];
            } else if (categoryId === '0') {
                content = [...DEMO_MOVIES, DEMO_TV_SHOW];
            } else {
                content = DEMO_MOVIES.slice(0, 5);
            }

            sendDirectResponse(res, {
                total_items: String(content.length),
                max_page_items: 14,
                selected_item: 0,
                cur_page: 1,
                data: content
            });
        }
        return;
    }

    // 8. Create Link - return playback URL
    if (action === 'create_link') {
        console.log('  -> Create link request');
        sendJsResponse(res, {
            cmd: BIG_BUCK_BUNNY_URL
        });
        return;
    }

    // 9. Radio - return empty
    if (type === 'radio' && action === 'get_ordered_list') {
        console.log('  -> Get radio list request (returning empty)');
        sendDirectResponse(res, {
            total_items: '0',
            max_page_items: 14,
            selected_item: 0,
            cur_page: 1,
            data: []
        });
        return;
    }

    // Default 404
    console.log('  -> Unhandled request');
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('Not found');
});

server.listen(PORT, () => {
    console.log('========================================');
    console.log('Demo Stalker Portal Mock Server');
    console.log('========================================');
    console.log(`Server running at http://localhost:${PORT}`);
    console.log('');
    console.log('Add this portal to your app:');
    console.log(`  URL: http://localhost:${PORT}`);
    console.log('  MAC: 00:1A:79:00:00:01 (or any MAC)');
    console.log('  Model: MAG250');
    console.log('  Serial: (leave default)');
    console.log('');
    console.log('Content Library:');
    console.log('  📁 6 VOD Categories');
    console.log('  🎬 10 Movies');
    console.log('  📺 1 TV Show (2 seasons, 8 episodes each)');
    console.log('  📡 8 Live TV Channels');
    console.log('  🎭 6 TV Genres');
    console.log('  📻 No Radio Stations');
    console.log('');
    console.log('Categories:');
    console.log('  • Action & Adventure');
    console.log('  • Animation');
    console.log('  • Comedy');
    console.log('  • Family');
    console.log('  • Latest');
    console.log('  • TV Shows');
    console.log('========================================');
});
