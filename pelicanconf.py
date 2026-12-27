AUTHOR = 'Ryan Lanigan'
SITENAME = "Ryan's Thoughts"
SITEURL = ""

PATH = "content"

TIMEZONE = 'America/Denver'

DEFAULT_LANG = 'en'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Public apps hosted alongside the blog on lanigan.xyz
THEME_TEMPLATES_OVERRIDES = ["templates"]
MENUITEMS = (("Tools", "/#tools"),)
TOOLS = (
    ("Contour", "/contour.html", "Compare runs using GPX files."),
    ("Parry Tools", "/parry/", "Format tournament results and compare seeds with final placements."),
    ("Prize Lab", "/tcg/", "Simulate Pokémon TCG matchups and test card swaps."),
    ("Scrabble", "/scrabble.html", "Look up two-letter Scrabble words."),
    ("Tourknee", "/tourknee/", "Explore CO Melee tournament results and league rankings."),
)

# Blogroll
LINKS = (
    ("Pelican", "https://getpelican.com/"),
)

# Social widget
SOCIAL = (
    ("No", "#"),
)

DEFAULT_PAGINATION = False

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True
