"""
Word List Module - Base vocabulary for translation
Contains ~500 words organized by part of speech
Based on Swadesh list + common vocabulary
"""

# =============================================================================
# NOUNS (~200 words, 40%)
# =============================================================================

NOUNS = [
    # Body parts
    "head", "hair", "eye", "ear", "nose", "mouth", "tooth", "tongue", "lip",
    "face", "neck", "arm", "hand", "finger", "nail", "leg", "foot", "knee",
    "heart", "blood", "bone", "skin", "back", "stomach", "shoulder", "chest",
    
    # Family
    "mother", "father", "parent", "child", "son", "daughter", "brother", "sister",
    "husband", "wife", "grandfather", "grandmother", "uncle", "aunt", "cousin",
    "family", "baby", "man", "woman", "person", "people",
    
    # Nature
    "sun", "moon", "star", "sky", "cloud", "rain", "snow", "wind", "storm",
    "water", "river", "lake", "sea", "ocean", "wave", "ice", "fire", "smoke",
    "earth", "ground", "stone", "rock", "sand", "dust", "mud", "mountain",
    "hill", "valley", "forest", "tree", "leaf", "branch", "root", "flower",
    "grass", "seed", "fruit", "wood",
    
    # Animals
    "animal", "bird", "fish", "dog", "cat", "horse", "cow", "pig", "sheep",
    "goat", "wolf", "bear", "lion", "snake", "worm", "insect", "ant", "bee",
    "spider", "mouse", "rabbit", "deer", "fox", "eagle", "owl", "frog",
    
    # Food and drink
    "food", "meat", "bread", "milk", "egg", "salt", "honey", "rice", "grain",
    "vegetable", "apple", "wine", "beer", "meal", "breakfast", "dinner",
    
    # Objects
    "house", "home", "door", "window", "wall", "floor", "roof", "room",
    "bed", "table", "chair", "fire", "light", "candle", "lamp", "mirror",
    "knife", "sword", "bow", "arrow", "axe", "hammer", "needle", "thread",
    "rope", "wheel", "boat", "ship", "road", "path", "bridge", "gate",
    "key", "lock", "box", "bag", "cup", "bowl", "plate", "pot", "book",
    "pen", "paper", "letter", "cloth", "clothes", "shirt", "dress", "shoe",
    "hat", "ring", "gold", "silver", "iron", "copper", "money", "coin",
    
    # Abstract nouns
    "name", "word", "language", "voice", "sound", "song", "story", "dream",
    "thought", "idea", "truth", "lie", "love", "hate", "fear", "hope",
    "joy", "sorrow", "anger", "pain", "peace", "war", "death", "life",
    "birth", "age", "time", "day", "night", "morning", "evening", "year",
    "month", "week", "hour", "moment", "spring", "summer", "autumn", "winter",
    "beginning", "end", "middle", "side", "top", "bottom", "front", "back",
    "left", "right", "north", "south", "east", "west", "way", "place",
    "world", "country", "city", "town", "village", "land", "island", "field",
    
    # Social
    "king", "queen", "lord", "master", "servant", "slave", "soldier", "warrior",
    "priest", "god", "spirit", "soul", "magic", "power", "law", "rule",
    "friend", "enemy", "stranger", "guest", "group", "tribe", "nation",
    "work", "game", "gift", "price", "trade",
]

# =============================================================================
# VERBS (~125 words, 25%)
# =============================================================================

VERBS = [
    # Basic actions
    "be", "have", "do", "make", "go", "come", "take", "give", "get", "put",
    "say", "tell", "speak", "ask", "answer", "call", "name",
    
    # Movement
    "walk", "run", "jump", "fly", "swim", "crawl", "climb", "fall", "rise",
    "sit", "stand", "lie", "turn", "move", "stop", "follow", "lead",
    "enter", "leave", "arrive", "return", "pass", "cross", "reach",
    
    # Senses
    "see", "look", "watch", "hear", "listen", "smell", "taste", "touch", "feel",
    
    # Mental
    "think", "know", "believe", "understand", "remember", "forget", "learn",
    "teach", "want", "need", "like", "love", "hate", "fear", "hope", "wish",
    "choose", "decide", "try", "plan", "mean",
    
    # Physical
    "eat", "drink", "sleep", "wake", "breathe", "live", "die", "kill", "hurt",
    "heal", "grow", "change", "become", "begin", "start", "end", "finish",
    "continue", "wait", "rest",
    
    # Manipulation
    "hold", "carry", "pull", "push", "throw", "catch", "drop", "pick", "lift",
    "cut", "break", "tear", "join", "tie", "bind", "open", "close", "cover",
    "hide", "show", "find", "lose", "seek", "search",
    
    # Creation/destruction
    "build", "create", "destroy", "burn", "cook", "wash", "clean", "fill",
    "empty", "pour", "mix", "separate", "gather", "spread",
    
    # Social
    "meet", "help", "save", "protect", "fight", "attack", "defend", "win",
    "lose", "play", "work", "pay", "buy", "sell", "trade", "share",
    "send", "receive", "bring", "allow", "forbid", "command", "obey",
    "promise", "thank", "praise", "blame",
    
    # Other
    "use", "keep", "leave", "stay", "remain", "seem", "appear", "exist",
    "happen", "cause", "let", "force",
]

# =============================================================================
# ADJECTIVES (~75 words, 15%)
# =============================================================================

ADJECTIVES = [
    # Size
    "big", "small", "large", "little", "tall", "short", "long", "wide",
    "narrow", "thick", "thin", "deep", "shallow", "high", "low",
    
    # Quality
    "good", "bad", "new", "old", "young", "ancient", "fresh", "rotten",
    "clean", "dirty", "pure", "beautiful", "ugly", "bright", "dark",
    "light", "heavy", "hard", "soft", "rough", "smooth", "sharp", "dull",
    "wet", "dry", "hot", "cold", "warm", "cool",
    
    # Colors
    "white", "black", "red", "blue", "green", "yellow", "brown", "gray",
    
    # States
    "full", "empty", "open", "closed", "alive", "dead", "free", "safe",
    "dangerous", "strong", "weak", "fast", "slow", "quick", "loud", "quiet",
    "rich", "poor", "happy", "sad", "angry", "afraid", "brave", "wise",
    "foolish", "true", "false", "real", "fake", "same", "different",
    "other", "whole", "broken", "ready", "busy", "tired", "hungry",
    "thirsty", "sick", "healthy",
    
    # Quantity
    "many", "few", "some", "all", "each", "every", "both", "half",
    "first", "last", "next", "final",
]

# =============================================================================
# ADVERBS (~50 words, 10%)
# =============================================================================

ADVERBS = [
    # Time
    "now", "then", "today", "yesterday", "tomorrow", "soon", "later",
    "already", "still", "yet", "always", "never", "sometimes", "often",
    "usually", "again", "once", "twice", "before", "after", "finally",
    
    # Place
    "here", "there", "where", "everywhere", "nowhere", "somewhere",
    "inside", "outside", "above", "below", "near", "far", "away",
    "forward", "backward", "up", "down",
    
    # Manner
    "well", "badly", "quickly", "slowly", "carefully", "easily",
    "hardly", "completely", "almost", "enough", "too", "very", "really",
    "just", "only", "also", "even", "perhaps", "maybe", "certainly",
    "probably", "possibly",
]

# =============================================================================
# FUNCTION WORDS (~50 words, 10%)
# =============================================================================

PRONOUNS = [
    "I", "you", "he", "she", "it", "we", "they",
    "me", "him", "her", "us", "them",
    "my", "your", "his", "her", "its", "our", "their",
    "myself", "yourself", "himself", "herself", "itself", "ourselves", "themselves",
    "this", "that", "these", "those",
    "who", "what", "which", "whose", "whom",
    "someone", "something", "anyone", "anything", "everyone", "everything",
    "no one", "nothing",
]

PREPOSITIONS = [
    "in", "on", "at", "to", "from", "with", "without", "by", "for",
    "of", "about", "through", "between", "among", "under", "over",
    "before", "after", "during", "until", "since", "into", "out of",
    "toward", "against", "along", "across", "around", "behind",
]

CONJUNCTIONS = [
    "and", "or", "but", "if", "when", "while", "because", "although",
    "unless", "until", "as", "than", "that", "whether", "so", "yet",
]

ARTICLES = ["the", "a", "an"]

NUMBERS = [
    "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
    "eleven", "twelve", "twenty", "hundred", "thousand", "million",
    "first", "second", "third", "fourth", "fifth",
]

INTERJECTIONS = [
    "yes", "no", "hello", "goodbye", "please", "thank you", "sorry",
    "oh", "ah", "wow", "ouch", "hey",
]

# =============================================================================
# COMBINED WORD LIST WITH PARTS OF SPEECH
# =============================================================================

def get_word_list() -> dict:
    """Return all words organized by part of speech"""
    return {
        'noun': NOUNS,
        'verb': VERBS,
        'adjective': ADJECTIVES,
        'adverb': ADVERBS,
        'pronoun': PRONOUNS,
        'preposition': PREPOSITIONS,
        'conjunction': CONJUNCTIONS,
        'article': ARTICLES,
        'number': NUMBERS,
        'interjection': INTERJECTIONS,
    }


def get_all_words_with_pos() -> list:
    """Return list of (word, part_of_speech) tuples"""
    words = []
    word_list = get_word_list()
    
    for pos, word_group in word_list.items():
        for word in word_group:
            words.append((word, pos))
    
    return words


def get_word_count_by_pos() -> dict:
    """Return count of words by part of speech"""
    word_list = get_word_list()
    return {pos: len(words) for pos, words in word_list.items()}


def get_total_word_count() -> int:
    """Return total number of words"""
    return sum(get_word_count_by_pos().values())


# Abbreviations for parts of speech
POS_ABBREVIATIONS = {
    'noun': 'n',
    'verb': 'v',
    'adjective': 'adj',
    'adverb': 'adv',
    'pronoun': 'pron',
    'preposition': 'prep',
    'conjunction': 'conj',
    'article': 'art',
    'number': 'num',
    'interjection': 'interj',
}

POS_FULL_NAMES = {v: k for k, v in POS_ABBREVIATIONS.items()}


# =============================================================================
# DERIVED WORD PATTERNS (for affix generation)
# =============================================================================

DERIVATION_PATTERNS = {
    # Adjective derivations
    'ADVERB': {
        'base_pos': 'adjective',
        'result_pos': 'adverb',
        'description': 'adjective → adverb (quickly from quick)',
    },
    'QUALITY.OF.BEING': {
        'base_pos': 'adjective',
        'result_pos': 'noun',
        'description': 'adjective → noun (happiness from happy)',
    },
    'TO.MAKE': {
        'base_pos': 'adjective',
        'result_pos': 'verb',
        'description': 'adjective → verb (to purify from pure)',
    },
    
    # Noun derivations
    'HAVING.QUALITY.OF': {
        'base_pos': 'noun',
        'result_pos': 'adjective',
        'description': 'noun → adjective having quality (watery from water)',
    },
    'RELATING.TO': {
        'base_pos': 'noun',
        'result_pos': 'adjective',
        'description': 'noun → adjective relating to (economic from economy)',
    },
    'NOUN.TO.VERB': {
        'base_pos': 'noun',
        'result_pos': 'verb',
        'description': 'noun → verb (to hammer from hammer)',
    },
    
    # Verb derivations
    'RESULT.OF.DOING': {
        'base_pos': 'verb',
        'result_pos': 'adjective',
        'description': 'verb → adjective result (broken from break)',
    },
    'TENDING.TO': {
        'base_pos': 'verb',
        'result_pos': 'adjective',
        'description': 'verb → adjective tending to (talkative from talk)',
    },
    'ACT.OF': {
        'base_pos': 'verb',
        'result_pos': 'noun',
        'description': 'verb → noun act of (arrival from arrive)',
    },
    'PRODUCT.OF': {
        'base_pos': 'verb',
        'result_pos': 'noun',
        'description': 'verb → noun product (building from build)',
    },
    'DOER': {
        'base_pos': 'verb',
        'result_pos': 'noun',
        'description': 'verb → noun one who does (teacher from teach)',
    },
    'PLACE.OF': {
        'base_pos': 'noun',
        'result_pos': 'noun',
        'description': 'noun → noun place of (bakery from bake)',
    },
    
    # Size derivations
    'DIM': {
        'base_pos': 'noun',
        'result_pos': 'noun',
        'description': 'diminutive (booklet from book)',
    },
    'AUG': {
        'base_pos': 'noun',
        'result_pos': 'noun',
        'description': 'augmentative (large version)',
    },
}
