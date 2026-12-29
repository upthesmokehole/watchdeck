"""
Checks Watchdeck's assumptions against POV's real code, with Kodi and the network stubbed.
Nothing is scraped, resolved or streamed.
  python3 -I pov_contract_test.py <unzipped plugin.video.pov> <kodi-addon/service.py> <play links, JSON>
"""
import json, re, sys, types, unittest
from unittest.mock import MagicMock
from urllib.parse import parse_qsl
POV, SERVICE, LINKS = sys.argv[1:4]; sys.argv = sys.argv[:1]
sys.path[:0] = [POV + '/resources/lib', POV + '/lib']

class Tag:
    def __init__(s): s.got = {}
    def __getattr__(s, n): return lambda *a, **k: s.got.__setitem__(n, a[0] if a else None)
class Item:
    def __init__(s, *a, **k): s.tag = Tag()
    def getVideoInfoTag(s, *a, **k): return s.tag
    def __getattr__(s, n): return lambda *a, **k: None
class Actor:
    def __init__(s, name='', role='', order=0, thumbnail=''): s.name, s.role = name, role
for m in ('xbmc', 'xbmcgui', 'xbmcplugin', 'xbmcvfs', 'xbmcaddon', 'requests', 'requests.adapters', 'urllib3', 'urllib3.util', 'urllib3.util.retry'):
    sys.modules[m] = MagicMock(name=m)
class Base: pass
import xbmc, xbmcgui
xbmc.Player = type('Player', (Base,), {}); xbmc.Monitor = type('Monitor', (Base,), {}); xbmc.Actor = Actor
xbmcgui.ListItem = Item
xbmcgui.WindowXMLDialog = type('W', (Base,), {}); xbmcgui.WindowXML = type('W2', (Base,), {})
xbmc.getInfoLabel = lambda *_: '21.3 (21.3.0)'
from modules import kodi_utils
kodi_utils.get_kodi_version = lambda: 21
kodi_utils.make_listitem = Item
from modules import player, entry
from indexers import trakt_api

class Contract(unittest.TestCase):
    def tag(self, meta):
        p = player.POVPlayer.__new__(player.POVPlayer)
        p.meta, p.meta_get = meta, meta.get
        p.mediatype, p.tmdb_id, p.imdb_id, p.tvdb_id = meta['mediatype'], meta['tmdb_id'], 'tt1', 9
        return p.make_listitem().tag.got
    def test_episode_carries_what_cast_and_info_needs(self):
        g = self.tag({'mediatype': 'episode', 'tmdb_id': 1396, 'season': 2, 'episode': 4, 'tvshowtitle': 'Show', 'title': 'Show', 'ep_name': 'Low Water', 'plot': 'x', 'cast': [{'name': 'A', 'role': 'B', 'thumbnail': ''}]})
        self.assertEqual(g['setUniqueIDs']['tmdb'], '1396')       # the SHOW's id
        self.assertEqual((g['setSeason'], g['setEpisode'], g['setTitle'], g['setTvShowTitle'], g['setMediaType']), (2, 4, 'Low Water', 'Show', 'episode'))
        self.assertEqual((g['setCast'][0].name, g['setCast'][0].role), ('A', 'B'))
    def test_film_carries_its_id(self):
        g = self.tag({'mediatype': 'movie', 'tmdb_id': 238, 'title': 'Film', 'cast': []})
        self.assertEqual((g['setUniqueIDs']['tmdb'], g['setMediaType']), ('238', 'movie'))
    def test_play_links_are_accepted_end_to_end(self):
        allowed = re.compile(re.search(r'POV_PLAY = re\.compile\(r"(.+)"\)', __import__("pathlib").Path(SERVICE).read_text(encoding="utf-8")).group(1))
        for query in json.loads(__import__("pathlib").Path(LINKS).read_text()):
            self.assertRegex('plugin://plugin.video.pov/' + query, allowed)
            p = dict(parse_qsl(query[1:]))
            self.assertIn(p['mode'], entry.POV_ROUTES); self.assertTrue(p['tmdb_id'].isdigit())
            if p.get('mediatype') == 'episode': int(p['season']); int(p['episode'])
    def test_watched_save_is_tried_once_and_lost_if_trakt_is_down(self):
        tries = []
        def down(*a, **k): tries.append(k); raise ConnectionError('Trakt is down')
        trakt_api.session = types.SimpleNamespace(request=down)
        with self.assertRaises(TypeError):   # raised inside a background thread in POV, so nobody sees it
            trakt_api.trakt_watched_unwatched('mark_as_watched', 'episode', 1396, 0, 2, 4)
        self.assertEqual(len(tries), 1)
        self.assertNotIn('watched_at', json.dumps(tries[0]['json']))
unittest.main(verbosity=2)
