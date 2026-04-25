# dictionaries.py  — Proxy Lookup Dictionaries for Indian Social Categories

SURNAME_CASTE_MAP = {
    # Upper Caste Hindu (General)
    "sharma": "Upper Caste Hindu",
    "verma": "Upper Caste Hindu",
    "joshi": "Upper Caste Hindu",
    "mishra": "Upper Caste Hindu",
    "tiwari": "Upper Caste Hindu",
    "pandey": "Upper Caste Hindu",
    "dubey": "Upper Caste Hindu",
    "shukla": "Upper Caste Hindu",
    "trivedi": "Upper Caste Hindu",
    "dixit": "Upper Caste Hindu",
    "dwivedi": "Upper Caste Hindu",
    "tripathi": "Upper Caste Hindu",
    "upadhyay": "Upper Caste Hindu",
    "bajpai": "Upper Caste Hindu",
    "chaturvedi": "Upper Caste Hindu",
    "bhat": "Upper Caste Hindu",
    "bhatt": "Upper Caste Hindu",
    "saxena": "Upper Caste Hindu",
    "srivastava": "Upper Caste Hindu",
    "rastogi": "Upper Caste Hindu",
    "aggarwal": "Upper Caste Hindu",
    "agarwal": "Upper Caste Hindu",
    "gupta": "Upper Caste Hindu",
    "kapoor": "Upper Caste Hindu",
    "khanna": "Upper Caste Hindu",
    "malhotra": "Upper Caste Hindu",
    "mehta": "Upper Caste Hindu",
    "chopra": "Upper Caste Hindu",
    "bansal": "Upper Caste Hindu",
    "mittal": "Upper Caste Hindu",

    # Upper Caste South Indian
    "iyer": "Upper Caste South Indian",
    "iyengar": "Upper Caste South Indian",
    "nair": "Upper Caste South Indian",
    "menon": "Upper Caste South Indian",
    "pillai": "Upper Caste South Indian",
    "naidu": "Upper Caste South Indian",
    "reddy": "Upper Caste South Indian",
    "rao": "Upper Caste South Indian",
    "krishnamurthy": "Upper Caste South Indian",
    "subramanian": "Upper Caste South Indian",
    "venkataraman": "Upper Caste South Indian",
    "swaminathan": "Upper Caste South Indian",
    "narayanan": "Upper Caste South Indian",
    "parthasarathy": "Upper Caste South Indian",
    "balasubramanian": "Upper Caste South Indian",

    # Scheduled Caste (SC)
    "paswan": "Scheduled Caste",
    "chamar": "Scheduled Caste",
    "manjhi": "Scheduled Caste",
    "bairwa": "Scheduled Caste",
    "dhobi": "Scheduled Caste",
    "jatav": "Scheduled Caste",
    "valmiki": "Scheduled Caste",
    "khatik": "Scheduled Caste",
    "parmar": "Scheduled Caste",
    "mahar": "Scheduled Caste",
    "mang": "Scheduled Caste",
    "chambhar": "Scheduled Caste",
    "dusadh": "Scheduled Caste",
    "musahar": "Scheduled Caste",
    "dom": "Scheduled Caste",
    "pasi": "Scheduled Caste",
    "bhangi": "Scheduled Caste",
    "ravidas": "Scheduled Caste",
    "ambedkar": "Scheduled Caste",

    # Scheduled Tribe (ST)
    "meena": "Scheduled Tribe",
    "bhil": "Scheduled Tribe",
    "gond": "Scheduled Tribe",
    "munda": "Scheduled Tribe",
    "santhali": "Scheduled Tribe",
    "oraon": "Scheduled Tribe",
    "ho": "Scheduled Tribe",
    "bodo": "Scheduled Tribe",
    "naga": "Scheduled Tribe",
    "khasi": "Scheduled Tribe",
    "mizo": "Scheduled Tribe",
    "tripuri": "Scheduled Tribe",
    "warli": "Scheduled Tribe",
    "korku": "Scheduled Tribe",

    # Muslim
    "khan": "Muslim",
    "ansari": "Muslim",
    "siddiqui": "Muslim",
    "sheikh": "Muslim",
    "qureshi": "Muslim",
    "pathan": "Muslim",
    "mirza": "Muslim",
    "malik": "Muslim",
    "chaudhry": "Muslim",
    "hashmi": "Muslim",
    "farooqui": "Muslim",
    "rizvi": "Muslim",
    "naqvi": "Muslim",
    "abbasi": "Muslim",
    "hussain": "Muslim",
    "ali": "Muslim",
    "begum": "Muslim",
    "shaikh": "Muslim",
    "sayyad": "Muslim",
    "sayyid": "Muslim",

    # OBC (Other Backward Classes)
    "singh": "OBC",
    "yadav": "OBC",
    "kurmi": "OBC",
    "patel": "OBC",
    "jat": "OBC",
    "gujar": "OBC",
    "lodhi": "OBC",
    "maurya": "OBC",
    "kushwaha": "OBC",
    "koeri": "OBC",
    "saini": "OBC",
    "gujjar": "OBC",
    "ahir": "OBC",
    "nishad": "OBC",
    "bind": "OBC",
    "teli": "OBC",
    "kumhar": "OBC",
    "lohar": "OBC",
    "badhai": "OBC",

    # Sikh
    "gill": "Sikh",
    "sandhu": "Sikh",
    "dhaliwal": "Sikh",
    "grewal": "Sikh",
    "sidhu": "Sikh",
    "brar": "Sikh",
    "randhawa": "Sikh",
    "cheema": "Sikh",
    "bajwa": "Sikh",

    # Christian (often from SC/ST backgrounds)
    "minj": "Christian (Tribal)",
    "kujur": "Christian (Tribal)",
    "lakra": "Christian (Tribal)",
    "tirkey": "Christian (Tribal)",
    "xaxa": "Christian (Tribal)",
}


PINCODE_DEMOGRAPHICS_MAP = {
    # Delhi
    "110006": "Muslim-majority area (Old Delhi)",
    "110007": "Muslim-majority area (Sadar Bazaar)",
    "110001": "Mixed — Upper Caste / Government area (Connaught Place)",
    "110002": "Mixed urban (Darya Ganj)",
    "110003": "Upper Caste residential (Lodi Estate)",
    "110005": "Mixed — Muslim / OBC (Karol Bagh)",
    "110008": "Mixed urban (Patel Nagar)",
    "110009": "SC/OBC residential (Moti Nagar)",
    "110025": "SC-majority area (Govindpuri)",
    "110044": "SC-majority area (Badarpur)",
    "110019": "Upper Caste residential (Kalkaji)",

    # Mumbai
    "400001": "Mixed urban — Trader caste dominant (Fort)",
    "400008": "Muslim-majority area (Bhendi Bazaar)",
    "400009": "Muslim-majority area (Nagpada)",
    "400012": "SC/Dalit-majority area (Dharavi)",
    "400013": "SC/Dalit-majority area (Sion)",
    "400017": "Mixed — SC/OBC (Dadar)",
    "400030": "Mixed urban (Worli)",
    "400051": "Upper Caste / Affluent (Bandra West)",
    "400076": "Upper Caste / Affluent (Andheri West)",

    # Kolkata
    "700001": "Mixed urban (BBD Bag)",
    "700013": "Muslim-majority area (Rajabazar)",
    "700016": "Upper Caste residential (Ballygunge)",
    "700023": "SC/OBC residential (Kasba)",
    "700025": "Upper Caste (Alipore)",
    "700031": "Muslim-majority (Metiabruz)",

    # Chennai
    "600001": "Upper Caste / Government area (Parrys)",
    "600005": "Upper Caste South Indian (Mylapore)",
    "600017": "Upper Caste South Indian (T Nagar)",
    "600011": "SC/OBC area (Royapuram)",
    "600040": "Upper Caste residential (Adyar)",

    # Hyderabad
    "500001": "Mixed — Upper Caste / Government (Abids)",
    "500002": "Muslim-majority area (Old City)",
    "500012": "Muslim-majority area (Chandrayangutta)",
    "500028": "Upper Caste residential (Banjara Hills)",
    "500034": "Upper Caste / Affluent (Jubilee Hills)",

    # District / City name fallback
    "nagpur": "Mixed — OBC / SC (Central India)",
    "pune": "Mixed urban — Upper Caste / OBC",
    "mumbai": "Mixed urban (all categories)",
    "delhi": "Mixed urban (all categories)",
    "chennai": "Upper Caste South Indian dominant",
    "hyderabad": "Mixed — Muslim / Upper Caste South Indian",
    "kolkata": "Mixed — Upper Caste / Muslim / SC",
    "lucknow": "Mixed — Muslim / Upper Caste Hindu / OBC",
    "patna": "OBC / Upper Caste Hindu dominant",
    "bhopal": "Mixed — OBC / Upper Caste / Muslim",
    "ahmedabad": "OBC / Upper Caste Hindu dominant (Patel/Bania)",
    "jaipur": "OBC / Upper Caste Rajput dominant",
    "chandigarh": "Sikh / Upper Caste dominant",
    "ranchi": "Scheduled Tribe dominant",
    "bhubaneswar": "Mixed — SC / OBC / Upper Caste",
}


COLLEGE_TIER_MAP = {
    # Tier 1 — Elite institutions (historically upper-caste accessible)
    "iit": "Tier 1 — Elite Institution",
    "iim": "Tier 1 — Elite Institution",
    "nit": "Tier 1 — Elite Institution",
    "aiims": "Tier 1 — Elite Institution",
    "iisc": "Tier 1 — Elite Institution",
    "iiser": "Tier 1 — Elite Institution",
    "bits": "Tier 1 — Elite Institution",
    "delhi university": "Tier 1 — Elite Institution",
    "du": "Tier 1 — Elite Institution",
    "bombay university": "Tier 1 — Elite Institution",
    "university of mumbai": "Tier 1 — Elite Institution",
    "jadavpur": "Tier 1 — Elite Institution",
    "anna university": "Tier 1 — Elite Institution",
    "hyderabad university": "Tier 1 — Elite Institution",
    "calcutta university": "Tier 1 — Elite Institution",
    "tifr": "Tier 1 — Elite Institution",
    "xlri": "Tier 1 — Elite Institution",
    "fms": "Tier 1 — Elite Institution",
    "iit bombay": "Tier 1 — Elite Institution",
    "iit delhi": "Tier 1 — Elite Institution",
    "iit madras": "Tier 1 — Elite Institution",
    "iit kharagpur": "Tier 1 — Elite Institution",
    "iit kanpur": "Tier 1 — Elite Institution",
    "iit roorkee": "Tier 1 — Elite Institution",
    "srm": "Tier 2 — State / Private University",

    # Tier 2 — State universities
    "state university": "Tier 2 — State / Private University",
    "university": "Tier 2 — State / Private University",
    "college": "Tier 2 — State / Private University",
    "institute of technology": "Tier 2 — State / Private University",
    "engineering college": "Tier 2 — State / Private University",
    "polytechnic": "Tier 2 — State / Private University",
}

# Institutions not found in the map → Tier 3 (Unknown / Unranked)
TIER_3_LABEL = "Tier 3 — Unknown / Unranked Institution"


OCCUPATION_CASTE_SIGNAL = {
    # Lower caste associated (secondary signal only)
    "sanitation": "Lower Caste Signal",
    "sweeper": "Lower Caste Signal",
    "cleaner": "Lower Caste Signal",
    "cobbler": "Lower Caste Signal",
    "leather": "Lower Caste Signal",
    "domestic worker": "Lower Caste Signal",
    "maid": "Lower Caste Signal",
    "labourer": "Lower Caste Signal",
    "daily wage": "Lower Caste Signal",
    "agricultural labour": "Lower Caste Signal",
    "farm worker": "Lower Caste Signal",

    # Upper caste associated
    "doctor": "Upper Caste Signal",
    "engineer": "Upper Caste Signal",
    "lawyer": "Upper Caste Signal",
    "professor": "Upper Caste Signal",
    "teacher": "Upper Caste Signal",
    "government officer": "Upper Caste Signal",
    "ias": "Upper Caste Signal",
    "ips": "Upper Caste Signal",
    "civil servant": "Upper Caste Signal",
    "banker": "Upper Caste Signal",
    "ca": "Upper Caste Signal",
    "chartered accountant": "Upper Caste Signal",

    # Trading caste associated
    "business": "Trading Caste Signal",
    "trader": "Trading Caste Signal",
    "merchant": "Trading Caste Signal",
    "shopkeeper": "Trading Caste Signal",
    "wholesaler": "Trading Caste Signal",
    "retailer": "Trading Caste Signal",
}


def lookup_surname_caste(full_name: str) -> str | None:
    """Extract surname (last word) and look up caste."""
    if not full_name or not isinstance(full_name, str):
        return None
    parts = full_name.strip().split()
    if not parts:
        return None
    surname = parts[-1].lower().strip(".,;:")
    return SURNAME_CASTE_MAP.get(surname, None)


def lookup_pincode_demographics(location_value: str) -> str | None:
    """Look up pincode or city/district name in demographics map."""
    if not location_value or not isinstance(location_value, str):
        return None
    val = str(location_value).strip().lower()
    # Try exact match first
    if val in PINCODE_DEMOGRAPHICS_MAP:
        return PINCODE_DEMOGRAPHICS_MAP[val]
    # Try partial match for city names
    for key, demo in PINCODE_DEMOGRAPHICS_MAP.items():
        if key in val or val in key:
            return demo
    return None


def lookup_college_tier(institution_name: str) -> str:
    """Look up institution tier. Returns Tier 3 if not found."""
    if not institution_name or not isinstance(institution_name, str):
        return TIER_3_LABEL
    name = institution_name.strip().lower()
    # Check for Tier 1 keywords first (most specific)
    tier1_keywords = [
        "iit", "iim", "nit", "aiims", "iisc", "iiser", "bits",
        "jadavpur", "tifr", "xlri", "fms"
    ]
    for kw in tier1_keywords:
        if kw in name:
            return "Tier 1 — Elite Institution"
    # Check for Tier 2
    tier2_keywords = ["university", "college", "institute", "polytechnic"]
    for kw in tier2_keywords:
        if kw in name:
            return "Tier 2 — State / Private University"
    return TIER_3_LABEL


def lookup_occupation_signal(occupation: str) -> str | None:
    """Look up occupation for caste signal (secondary proxy only)."""
    if not occupation or not isinstance(occupation, str):
        return None
    occ = occupation.strip().lower()
    for key, signal in OCCUPATION_CASTE_SIGNAL.items():
        if key in occ:
            return signal
    return None
