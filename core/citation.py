from string import Template

APP_VERSION = "1.0.0"
APP_YEAR = "2026"
APP_TITLE = "LiLCA (Litter Impacts in LCA) Plastic Footprint Tool"
APP_URL = "https://lilca-plastic-footprint-tool.streamlit.app/"

_FIELDS = dict(version=APP_VERSION, year=APP_YEAR, title=APP_TITLE, url=APP_URL)

CITATION_APA = Template(
    "CIRAIG. ($year). $title (Version $version) [Computer software]. $url"
).substitute(_FIELDS)

CITATION_BIBTEX = Template("""@software{ciraig_lilca_pf_tool_$year,
  author  = {{CIRAIG}},
  title   = {{$title}},
  version = {$version},
  year    = {$year},
  url     = {$url},
  note    = {Computer software}
}
""").substitute(_FIELDS)

CITATION_RIS = Template("""TY  - COMP
AU  - CIRAIG
TI  - $title
PY  - $year
ET  - $version
PB  - CIRAIG
UR  - $url
ER  - 
""").substitute(_FIELDS)