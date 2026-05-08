"""
IPA Data Module - Complete International Phonetic Alphabet inventory
Contains consonants, vowels, diacritics, and phoneme metadata
"""

# =============================================================================
# CONSONANTS - Organized by manner and place of articulation
# =============================================================================

# Plosives/Stops
PLOSIVES = {
    'p': {'place': 'bilabial', 'voice': 'voiceless', 'description': 'voiceless bilabial plosive'},
    'b': {'place': 'bilabial', 'voice': 'voiced', 'description': 'voiced bilabial plosive'},
    't': {'place': 'alveolar', 'voice': 'voiceless', 'description': 'voiceless alveolar plosive'},
    'd': {'place': 'alveolar', 'voice': 'voiced', 'description': 'voiced alveolar plosive'},
    'ʈ': {'place': 'retroflex', 'voice': 'voiceless', 'description': 'voiceless retroflex plosive'},
    'ɖ': {'place': 'retroflex', 'voice': 'voiced', 'description': 'voiced retroflex plosive'},
    'c': {'place': 'palatal', 'voice': 'voiceless', 'description': 'voiceless palatal plosive'},
    'ɟ': {'place': 'palatal', 'voice': 'voiced', 'description': 'voiced palatal plosive'},
    'k': {'place': 'velar', 'voice': 'voiceless', 'description': 'voiceless velar plosive'},
    'g': {'place': 'velar', 'voice': 'voiced', 'description': 'voiced velar plosive'},
    'q': {'place': 'uvular', 'voice': 'voiceless', 'description': 'voiceless uvular plosive'},
    'ɢ': {'place': 'uvular', 'voice': 'voiced', 'description': 'voiced uvular plosive'},
    'ʔ': {'place': 'glottal', 'voice': 'voiceless', 'description': 'glottal stop'},
}

# Nasals
NASALS = {
    'm': {'place': 'bilabial', 'voice': 'voiced', 'description': 'bilabial nasal'},
    'ɱ': {'place': 'labiodental', 'voice': 'voiced', 'description': 'labiodental nasal'},
    'n': {'place': 'alveolar', 'voice': 'voiced', 'description': 'alveolar nasal'},
    'ɳ': {'place': 'retroflex', 'voice': 'voiced', 'description': 'retroflex nasal'},
    'ɲ': {'place': 'palatal', 'voice': 'voiced', 'description': 'palatal nasal'},
    'ŋ': {'place': 'velar', 'voice': 'voiced', 'description': 'velar nasal'},
    'ɴ': {'place': 'uvular', 'voice': 'voiced', 'description': 'uvular nasal'},
}

# Trills
TRILLS = {
    'ʙ': {'place': 'bilabial', 'voice': 'voiced', 'description': 'bilabial trill'},
    'r': {'place': 'alveolar', 'voice': 'voiced', 'description': 'alveolar trill'},
    'ʀ': {'place': 'uvular', 'voice': 'voiced', 'description': 'uvular trill'},
}

# Taps/Flaps
TAPS = {
    'ⱱ': {'place': 'labiodental', 'voice': 'voiced', 'description': 'labiodental flap'},
    'ɾ': {'place': 'alveolar', 'voice': 'voiced', 'description': 'alveolar tap'},
    'ɽ': {'place': 'retroflex', 'voice': 'voiced', 'description': 'retroflex flap'},
}

# Fricatives
FRICATIVES = {
    'ɸ': {'place': 'bilabial', 'voice': 'voiceless', 'description': 'voiceless bilabial fricative'},
    'β': {'place': 'bilabial', 'voice': 'voiced', 'description': 'voiced bilabial fricative'},
    'f': {'place': 'labiodental', 'voice': 'voiceless', 'description': 'voiceless labiodental fricative'},
    'v': {'place': 'labiodental', 'voice': 'voiced', 'description': 'voiced labiodental fricative'},
    'θ': {'place': 'dental', 'voice': 'voiceless', 'description': 'voiceless dental fricative'},
    'ð': {'place': 'dental', 'voice': 'voiced', 'description': 'voiced dental fricative'},
    's': {'place': 'alveolar', 'voice': 'voiceless', 'description': 'voiceless alveolar fricative'},
    'z': {'place': 'alveolar', 'voice': 'voiced', 'description': 'voiced alveolar fricative'},
    'ʃ': {'place': 'postalveolar', 'voice': 'voiceless', 'description': 'voiceless postalveolar fricative'},
    'ʒ': {'place': 'postalveolar', 'voice': 'voiced', 'description': 'voiced postalveolar fricative'},
    'ʂ': {'place': 'retroflex', 'voice': 'voiceless', 'description': 'voiceless retroflex fricative'},
    'ʐ': {'place': 'retroflex', 'voice': 'voiced', 'description': 'voiced retroflex fricative'},
    'ç': {'place': 'palatal', 'voice': 'voiceless', 'description': 'voiceless palatal fricative'},
    'ʝ': {'place': 'palatal', 'voice': 'voiced', 'description': 'voiced palatal fricative'},
    'x': {'place': 'velar', 'voice': 'voiceless', 'description': 'voiceless velar fricative'},
    'ɣ': {'place': 'velar', 'voice': 'voiced', 'description': 'voiced velar fricative'},
    'χ': {'place': 'uvular', 'voice': 'voiceless', 'description': 'voiceless uvular fricative'},
    'ʁ': {'place': 'uvular', 'voice': 'voiced', 'description': 'voiced uvular fricative'},
    'ħ': {'place': 'pharyngeal', 'voice': 'voiceless', 'description': 'voiceless pharyngeal fricative'},
    'ʕ': {'place': 'pharyngeal', 'voice': 'voiced', 'description': 'voiced pharyngeal fricative'},
    'h': {'place': 'glottal', 'voice': 'voiceless', 'description': 'voiceless glottal fricative'},
    'ɦ': {'place': 'glottal', 'voice': 'voiced', 'description': 'voiced glottal fricative'},
}

# Lateral Fricatives
LATERAL_FRICATIVES = {
    'ɬ': {'place': 'alveolar', 'voice': 'voiceless', 'description': 'voiceless alveolar lateral fricative'},
    'ɮ': {'place': 'alveolar', 'voice': 'voiced', 'description': 'voiced alveolar lateral fricative'},
}

# Approximants
APPROXIMANTS = {
    'ʋ': {'place': 'labiodental', 'voice': 'voiced', 'description': 'labiodental approximant'},
    'ɹ': {'place': 'alveolar', 'voice': 'voiced', 'description': 'alveolar approximant'},
    'ɻ': {'place': 'retroflex', 'voice': 'voiced', 'description': 'retroflex approximant'},
    'j': {'place': 'palatal', 'voice': 'voiced', 'description': 'palatal approximant'},
    'ɰ': {'place': 'velar', 'voice': 'voiced', 'description': 'velar approximant'},
    'w': {'place': 'labial-velar', 'voice': 'voiced', 'description': 'labial-velar approximant'},
    'ʍ': {'place': 'labial-velar', 'voice': 'voiceless', 'description': 'voiceless labial-velar fricative'},
    'ɥ': {'place': 'labial-palatal', 'voice': 'voiced', 'description': 'labial-palatal approximant'},
}

# Lateral Approximants
LATERAL_APPROXIMANTS = {
    'l': {'place': 'alveolar', 'voice': 'voiced', 'description': 'alveolar lateral approximant'},
    'ɭ': {'place': 'retroflex', 'voice': 'voiced', 'description': 'retroflex lateral approximant'},
    'ʎ': {'place': 'palatal', 'voice': 'voiced', 'description': 'palatal lateral approximant'},
    'ʟ': {'place': 'velar', 'voice': 'voiced', 'description': 'velar lateral approximant'},
}

# Affricates (common ones)
AFFRICATES = {
    'ts': {'place': 'alveolar', 'voice': 'voiceless', 'description': 'voiceless alveolar affricate'},
    'dz': {'place': 'alveolar', 'voice': 'voiced', 'description': 'voiced alveolar affricate'},
    'tʃ': {'place': 'postalveolar', 'voice': 'voiceless', 'description': 'voiceless postalveolar affricate'},
    'dʒ': {'place': 'postalveolar', 'voice': 'voiced', 'description': 'voiced postalveolar affricate'},
    'tɕ': {'place': 'alveolo-palatal', 'voice': 'voiceless', 'description': 'voiceless alveolo-palatal affricate'},
    'dʑ': {'place': 'alveolo-palatal', 'voice': 'voiced', 'description': 'voiced alveolo-palatal affricate'},
    'ʈʂ': {'place': 'retroflex', 'voice': 'voiceless', 'description': 'voiceless retroflex affricate'},
    'ɖʐ': {'place': 'retroflex', 'voice': 'voiced', 'description': 'voiced retroflex affricate'},
    'pf': {'place': 'labiodental', 'voice': 'voiceless', 'description': 'voiceless labiodental affricate'},
    'bv': {'place': 'labiodental', 'voice': 'voiced', 'description': 'voiced labiodental affricate'},
}

# Clicks
CLICKS = {
    'ʘ': {'place': 'bilabial', 'voice': 'voiceless', 'description': 'bilabial click'},
    'ǀ': {'place': 'dental', 'voice': 'voiceless', 'description': 'dental click'},
    'ǃ': {'place': 'alveolar', 'voice': 'voiceless', 'description': 'alveolar click'},
    'ǂ': {'place': 'palatal', 'voice': 'voiceless', 'description': 'palatal click'},
    'ǁ': {'place': 'lateral', 'voice': 'voiceless', 'description': 'lateral click'},
}

# Implosives
IMPLOSIVES = {
    'ɓ': {'place': 'bilabial', 'voice': 'voiced', 'description': 'voiced bilabial implosive'},
    'ɗ': {'place': 'alveolar', 'voice': 'voiced', 'description': 'voiced alveolar implosive'},
    'ʄ': {'place': 'palatal', 'voice': 'voiced', 'description': 'voiced palatal implosive'},
    'ɠ': {'place': 'velar', 'voice': 'voiced', 'description': 'voiced velar implosive'},
    'ʛ': {'place': 'uvular', 'voice': 'voiced', 'description': 'voiced uvular implosive'},
}

# Ejectives (marked with ʼ)
EJECTIVES = {
    'pʼ': {'place': 'bilabial', 'voice': 'voiceless', 'description': 'bilabial ejective'},
    'tʼ': {'place': 'alveolar', 'voice': 'voiceless', 'description': 'alveolar ejective'},
    'kʼ': {'place': 'velar', 'voice': 'voiceless', 'description': 'velar ejective'},
    'sʼ': {'place': 'alveolar', 'voice': 'voiceless', 'description': 'alveolar ejective fricative'},
    'tsʼ': {'place': 'alveolar', 'voice': 'voiceless', 'description': 'alveolar ejective affricate'},
    'tʃʼ': {'place': 'postalveolar', 'voice': 'voiceless', 'description': 'postalveolar ejective affricate'},
}

# Combined consonant dictionary
ALL_CONSONANTS = {}
ALL_CONSONANTS.update(PLOSIVES)
ALL_CONSONANTS.update(NASALS)
ALL_CONSONANTS.update(TRILLS)
ALL_CONSONANTS.update(TAPS)
ALL_CONSONANTS.update(FRICATIVES)
ALL_CONSONANTS.update(LATERAL_FRICATIVES)
ALL_CONSONANTS.update(APPROXIMANTS)
ALL_CONSONANTS.update(LATERAL_APPROXIMANTS)
ALL_CONSONANTS.update(AFFRICATES)
ALL_CONSONANTS.update(CLICKS)
ALL_CONSONANTS.update(IMPLOSIVES)
ALL_CONSONANTS.update(EJECTIVES)

# =============================================================================
# VOWELS - Organized by height, backness, and rounding
# =============================================================================

VOWELS = {
    # Close vowels
    'i': {'height': 'close', 'backness': 'front', 'rounded': False, 'description': 'close front unrounded'},
    'y': {'height': 'close', 'backness': 'front', 'rounded': True, 'description': 'close front rounded'},
    'ɨ': {'height': 'close', 'backness': 'central', 'rounded': False, 'description': 'close central unrounded'},
    'ʉ': {'height': 'close', 'backness': 'central', 'rounded': True, 'description': 'close central rounded'},
    'ɯ': {'height': 'close', 'backness': 'back', 'rounded': False, 'description': 'close back unrounded'},
    'u': {'height': 'close', 'backness': 'back', 'rounded': True, 'description': 'close back rounded'},
    
    # Near-close vowels
    'ɪ': {'height': 'near-close', 'backness': 'front', 'rounded': False, 'description': 'near-close front unrounded'},
    'ʏ': {'height': 'near-close', 'backness': 'front', 'rounded': True, 'description': 'near-close front rounded'},
    'ʊ': {'height': 'near-close', 'backness': 'back', 'rounded': True, 'description': 'near-close back rounded'},
    
    # Close-mid vowels
    'e': {'height': 'close-mid', 'backness': 'front', 'rounded': False, 'description': 'close-mid front unrounded'},
    'ø': {'height': 'close-mid', 'backness': 'front', 'rounded': True, 'description': 'close-mid front rounded'},
    'ɘ': {'height': 'close-mid', 'backness': 'central', 'rounded': False, 'description': 'close-mid central unrounded'},
    'ɵ': {'height': 'close-mid', 'backness': 'central', 'rounded': True, 'description': 'close-mid central rounded'},
    'ɤ': {'height': 'close-mid', 'backness': 'back', 'rounded': False, 'description': 'close-mid back unrounded'},
    'o': {'height': 'close-mid', 'backness': 'back', 'rounded': True, 'description': 'close-mid back rounded'},
    
    # Mid vowels
    'ə': {'height': 'mid', 'backness': 'central', 'rounded': False, 'description': 'mid central (schwa)'},
    
    # Open-mid vowels
    'ɛ': {'height': 'open-mid', 'backness': 'front', 'rounded': False, 'description': 'open-mid front unrounded'},
    'œ': {'height': 'open-mid', 'backness': 'front', 'rounded': True, 'description': 'open-mid front rounded'},
    'ɜ': {'height': 'open-mid', 'backness': 'central', 'rounded': False, 'description': 'open-mid central unrounded'},
    'ɞ': {'height': 'open-mid', 'backness': 'central', 'rounded': True, 'description': 'open-mid central rounded'},
    'ʌ': {'height': 'open-mid', 'backness': 'back', 'rounded': False, 'description': 'open-mid back unrounded'},
    'ɔ': {'height': 'open-mid', 'backness': 'back', 'rounded': True, 'description': 'open-mid back rounded'},
    
    # Near-open vowels
    'æ': {'height': 'near-open', 'backness': 'front', 'rounded': False, 'description': 'near-open front unrounded'},
    'ɐ': {'height': 'near-open', 'backness': 'central', 'rounded': False, 'description': 'near-open central'},
    
    # Open vowels
    'a': {'height': 'open', 'backness': 'front', 'rounded': False, 'description': 'open front unrounded'},
    'ɶ': {'height': 'open', 'backness': 'front', 'rounded': True, 'description': 'open front rounded'},
    'ä': {'height': 'open', 'backness': 'central', 'rounded': False, 'description': 'open central unrounded'},
    'ɑ': {'height': 'open', 'backness': 'back', 'rounded': False, 'description': 'open back unrounded'},
    'ɒ': {'height': 'open', 'backness': 'back', 'rounded': True, 'description': 'open back rounded'},
}

# Long vowels (marked with ː)
LONG_VOWELS = {f'{v}ː': {**data, 'long': True, 'description': f'long {data["description"]}'} 
               for v, data in VOWELS.items()}

# Common diphthongs
DIPHTHONGS = {
    'aɪ': {'description': 'diphthong (like "eye")'},
    'aʊ': {'description': 'diphthong (like "cow")'},
    'eɪ': {'description': 'diphthong (like "day")'},
    'oʊ': {'description': 'diphthong (like "go")'},
    'ɔɪ': {'description': 'diphthong (like "boy")'},
    'ɪə': {'description': 'diphthong (like "ear")'},
    'eə': {'description': 'diphthong (like "air")'},
    'ʊə': {'description': 'diphthong (like "cure")'},
    'aɪə': {'description': 'triphthong (like "fire")'},
    'aʊə': {'description': 'triphthong (like "hour")'},
}

# =============================================================================
# DEFAULT SPELLING RULES (IPA -> Romanization)
# =============================================================================

DEFAULT_SPELLING = {
    # Consonants
    'p': 'p', 'b': 'b', 't': 't', 'd': 'd', 'k': 'k', 'g': 'g',
    'ʔ': "'", 'q': 'q',
    'm': 'm', 'n': 'n', 'ŋ': 'ng', 'ɲ': 'ny', 'ɳ': 'n',
    'f': 'f', 'v': 'v', 's': 's', 'z': 'z',
    'ʃ': 'sh', 'ʒ': 'zh', 'ʂ': 'sh', 'ʐ': 'zh',
    'θ': 'th', 'ð': 'dh',
    'x': 'kh', 'ɣ': 'gh', 'χ': 'kh', 'ʁ': 'r',
    'h': 'h', 'ɦ': 'h',
    'ç': 'ch', 'ʝ': 'y',
    'ɸ': 'ph', 'β': 'bh',
    'r': 'r', 'ɾ': 'r', 'ɹ': 'r', 'ʀ': 'r', 'ɽ': 'r',
    'l': 'l', 'ɭ': 'l', 'ʎ': 'ly', 'ʟ': 'l',
    'j': 'y', 'w': 'w', 'ʍ': 'wh', 'ɥ': 'y',
    'ɬ': 'lh', 'ɮ': 'lh',
    
    # Affricates
    'ts': 'ts', 'dz': 'dz',
    'tʃ': 'ch', 'dʒ': 'j',
    'tɕ': 'ch', 'dʑ': 'j',
    'ʈʂ': 'ch', 'ɖʐ': 'zh',
    'pf': 'pf', 'bv': 'bv',
    
    # Retroflex
    'ʈ': 't', 'ɖ': 'd',
    
    # Palatal
    'c': 'ky', 'ɟ': 'gy',
    
    # Uvular
    'ɢ': 'g', 'ɴ': 'n',
    
    # Vowels
    'i': 'i', 'y': 'ü', 'ɨ': 'i', 'ʉ': 'u',
    'ɯ': 'u', 'u': 'u',
    'ɪ': 'i', 'ʏ': 'ü', 'ʊ': 'u',
    'e': 'e', 'ø': 'ö', 'ɘ': 'e', 'ɵ': 'ö',
    'ɤ': 'o', 'o': 'o',
    'ə': 'e', 'ɚ': 'er',
    'ɛ': 'e', 'œ': 'ö', 'ɜ': 'e', 'ɞ': 'ö',
    'ʌ': 'u', 'ɔ': 'o',
    'æ': 'a', 'ɐ': 'a',
    'a': 'a', 'ɶ': 'ö', 'ä': 'a',
    'ɑ': 'a', 'ɒ': 'o',
    
    # Long vowels (double the letter)
    'iː': 'ii', 'yː': 'üü', 'uː': 'uu',
    'eː': 'ee', 'øː': 'öö', 'oː': 'oo',
    'ɛː': 'ee', 'ɔː': 'oo',
    'aː': 'aa', 'ɑː': 'aa',
    
    # Diphthongs
    'aɪ': 'ai', 'aʊ': 'au', 'eɪ': 'ei', 'oʊ': 'ou',
    'ɔɪ': 'oi', 'ɪə': 'ia', 'eə': 'ea', 'ʊə': 'ua',
    
    # Special
    'ː': '',  # Length marker (handled separately)
}

# =============================================================================
# LANGUAGE PRESETS - Phoneme inventories based on real languages
# =============================================================================

LANGUAGE_PRESETS = {
    'arabic': {
        'consonants': ['b', 't', 'd', 'k', 'q', 'ʔ', 'm', 'n', 'f', 's', 'z', 'ʃ', 'x', 'ɣ', 'ħ', 'ʕ', 'h', 'r', 'l', 'w', 'j'],
        'vowels': ['a', 'i', 'u', 'aː', 'iː', 'uː'],
        'description': 'Arabic-style with pharyngeal consonants'
    },
    'dutch': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'ʔ', 'm', 'n', 'ŋ', 'f', 'v', 's', 'z', 'ʃ', 'ʒ', 'x', 'ɣ', 'h', 'r', 'l', 'w', 'j'],
        'vowels': ['i', 'y', 'u', 'ɪ', 'ʏ', 'ʊ', 'e', 'ø', 'o', 'ɛ', 'œ', 'ɔ', 'a', 'ɑ'],
        'description': 'Dutch-style with front rounded vowels'
    },
    'english': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ŋ', 'f', 'v', 'θ', 'ð', 's', 'z', 'ʃ', 'ʒ', 'h', 'tʃ', 'dʒ', 'r', 'l', 'w', 'j'],
        'vowels': ['i', 'ɪ', 'e', 'ɛ', 'æ', 'ɑ', 'ɔ', 'o', 'ʊ', 'u', 'ʌ', 'ə'],
        'description': 'English-style phonology'
    },
    'finnish': {
        'consonants': ['p', 't', 'k', 'ʔ', 'm', 'n', 'ŋ', 's', 'h', 'r', 'l', 'j', 'v'],
        'vowels': ['i', 'y', 'u', 'e', 'ø', 'o', 'æ', 'ɑ'],
        'description': 'Finnish-style with vowel harmony'
    },
    'french': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ɲ', 'ŋ', 'f', 'v', 's', 'z', 'ʃ', 'ʒ', 'ʁ', 'l', 'w', 'j', 'ɥ'],
        'vowels': ['i', 'y', 'u', 'e', 'ø', 'o', 'ɛ', 'œ', 'ɔ', 'a', 'ɑ', 'ə'],
        'description': 'French-style with nasal vowels'
    },
    'german': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'ʔ', 'm', 'n', 'ŋ', 'f', 'v', 's', 'z', 'ʃ', 'ʒ', 'ç', 'x', 'h', 'pf', 'ts', 'tʃ', 'r', 'l', 'j', 'w'],
        'vowels': ['i', 'y', 'u', 'ɪ', 'ʏ', 'ʊ', 'e', 'ø', 'o', 'ɛ', 'œ', 'ɔ', 'a', 'aː', 'eː', 'iː', 'oː', 'uː'],
        'description': 'German-style with umlauts'
    },
    'hawaiian': {
        'consonants': ['p', 'k', 'ʔ', 'm', 'n', 'h', 'l', 'w'],
        'vowels': ['a', 'e', 'i', 'o', 'u', 'aː', 'eː', 'iː', 'oː', 'uː'],
        'description': 'Hawaiian-style minimal consonants'
    },
    'hebrew': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'ʔ', 'm', 'n', 'f', 'v', 's', 'z', 'ʃ', 'x', 'ʁ', 'h', 'ts', 'tʃ', 'r', 'l', 'j', 'w'],
        'vowels': ['a', 'e', 'i', 'o', 'u'],
        'description': 'Hebrew-style phonology'
    },
    'hindi': {
        'consonants': ['p', 'pʰ', 'b', 'bʰ', 't', 'tʰ', 'd', 'dʰ', 'ʈ', 'ʈʰ', 'ɖ', 'ɖʰ', 'k', 'kʰ', 'g', 'gʰ', 'm', 'n', 'ɳ', 'ŋ', 'f', 's', 'z', 'ʃ', 'h', 'tʃ', 'tʃʰ', 'dʒ', 'dʒʰ', 'r', 'ɾ', 'l', 'j', 'w'],
        'vowels': ['ə', 'a', 'aː', 'i', 'iː', 'u', 'uː', 'e', 'eː', 'o', 'oː', 'ɛ', 'ɔ'],
        'description': 'Hindi-style with aspirates and retroflexes'
    },
    'hungarian': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ɲ', 'f', 'v', 's', 'z', 'ʃ', 'ʒ', 'h', 'ts', 'tʃ', 'dʒ', 'r', 'l', 'j'],
        'vowels': ['i', 'y', 'u', 'iː', 'yː', 'uː', 'e', 'ø', 'o', 'eː', 'øː', 'oː', 'ɛ', 'ɔ', 'a', 'aː'],
        'description': 'Hungarian-style with vowel length'
    },
    'indonesian': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'ʔ', 'm', 'n', 'ɲ', 'ŋ', 'f', 's', 'z', 'ʃ', 'x', 'h', 'tʃ', 'dʒ', 'r', 'l', 'w', 'j'],
        'vowels': ['i', 'u', 'e', 'ə', 'o', 'a'],
        'description': 'Indonesian-style phonology'
    },
    'irish': {
        'consonants': ['p', 'pʲ', 'b', 'bʲ', 't', 'tʲ', 'd', 'dʲ', 'k', 'kʲ', 'g', 'gʲ', 'm', 'mʲ', 'n', 'nʲ', 'ŋ', 'f', 'fʲ', 'v', 's', 'sʲ', 'ʃ', 'x', 'xʲ', 'ɣ', 'h', 'r', 'rʲ', 'l', 'lʲ', 'j', 'w'],
        'vowels': ['i', 'iː', 'u', 'uː', 'e', 'eː', 'o', 'oː', 'a', 'aː'],
        'description': 'Irish-style with palatalized consonants'
    },
    'italian': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ɲ', 'f', 'v', 's', 'z', 'ʃ', 'ts', 'dz', 'tʃ', 'dʒ', 'r', 'l', 'ʎ', 'j', 'w'],
        'vowels': ['i', 'u', 'e', 'o', 'ɛ', 'ɔ', 'a'],
        'description': 'Italian-style Romance phonology'
    },
    'japanese': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ŋ', 'ɸ', 's', 'z', 'ʃ', 'ʒ', 'ç', 'h', 'ts', 'tʃ', 'dʒ', 'ɾ', 'j', 'w'],
        'vowels': ['a', 'i', 'u', 'e', 'o', 'aː', 'iː', 'uː', 'eː', 'oː'],
        'description': 'Japanese-style with strict syllable structure'
    },
    'korean': {
        'consonants': ['p', 'pʰ', 'p͈', 'b', 't', 'tʰ', 't͈', 'd', 'k', 'kʰ', 'k͈', 'g', 'm', 'n', 'ŋ', 's', 's͈', 'h', 'tʃ', 'tʃʰ', 'tʃ͈', 'dʒ', 'ɾ', 'l', 'j', 'w'],
        'vowels': ['i', 'y', 'ɨ', 'u', 'e', 'ø', 'ʌ', 'o', 'ɛ', 'a'],
        'description': 'Korean-style with tense consonants'
    },
    'latin': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'kʷ', 'gʷ', 'm', 'n', 'f', 's', 'h', 'r', 'l', 'j', 'w'],
        'vowels': ['a', 'aː', 'e', 'eː', 'i', 'iː', 'o', 'oː', 'u', 'uː'],
        'description': 'Classical Latin phonology'
    },
    'mandarin': {
        'consonants': ['p', 'pʰ', 't', 'tʰ', 'k', 'kʰ', 'm', 'n', 'ŋ', 'f', 's', 'ʂ', 'ʐ', 'ɕ', 'x', 'ts', 'tsʰ', 'tʂ', 'tʂʰ', 'tɕ', 'tɕʰ', 'l', 'ɻ', 'j', 'w', 'ɥ'],
        'vowels': ['a', 'ə', 'ɛ', 'e', 'i', 'o', 'u', 'y', 'ɤ', 'ɚ'],
        'description': 'Mandarin Chinese phonology'
    },
    'mongolian': {
        'consonants': ['p', 'pʰ', 'b', 't', 'tʰ', 'd', 'k', 'kʰ', 'g', 'm', 'n', 'ŋ', 'f', 's', 'ʃ', 'x', 'ts', 'tʃ', 'dʒ', 'r', 'l', 'j', 'w'],
        'vowels': ['a', 'e', 'i', 'o', 'u', 'ʊ', 'ɔ', 'aː', 'eː', 'iː', 'oː', 'uː'],
        'description': 'Mongolian-style with vowel harmony'
    },
    'persian': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'ʔ', 'm', 'n', 'f', 'v', 's', 'z', 'ʃ', 'ʒ', 'x', 'ɣ', 'h', 'tʃ', 'dʒ', 'r', 'l', 'j', 'w'],
        'vowels': ['æ', 'e', 'i', 'o', 'u', 'ɒ'],
        'description': 'Persian/Farsi phonology'
    },
    'portuguese': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ɲ', 'f', 'v', 's', 'z', 'ʃ', 'ʒ', 'ʁ', 'l', 'ʎ', 'j', 'w'],
        'vowels': ['a', 'ɐ', 'e', 'ɛ', 'i', 'o', 'ɔ', 'u'],
        'description': 'Portuguese phonology'
    },
    'russian': {
        'consonants': ['p', 'pʲ', 'b', 'bʲ', 't', 'tʲ', 'd', 'dʲ', 'k', 'kʲ', 'g', 'gʲ', 'm', 'mʲ', 'n', 'nʲ', 'f', 'fʲ', 'v', 'vʲ', 's', 'sʲ', 'z', 'zʲ', 'ʃ', 'ʒ', 'x', 'xʲ', 'ts', 'tʃ', 'r', 'rʲ', 'l', 'lʲ', 'j'],
        'vowels': ['a', 'e', 'i', 'o', 'u', 'ɨ'],
        'description': 'Russian-style with palatalization'
    },
    'spanish': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ɲ', 'f', 'θ', 's', 'x', 'tʃ', 'r', 'ɾ', 'l', 'ʎ', 'j', 'w'],
        'vowels': ['a', 'e', 'i', 'o', 'u'],
        'description': 'Spanish phonology'
    },
    'swahili': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'm', 'mb', 'n', 'nd', 'ɲ', 'ɲdʒ', 'ŋ', 'ŋg', 'f', 'v', 'θ', 'ð', 's', 'z', 'ʃ', 'x', 'ɣ', 'h', 'tʃ', 'dʒ', 'r', 'l', 'j', 'w'],
        'vowels': ['a', 'e', 'i', 'o', 'u'],
        'description': 'Swahili-style with prenasalized stops'
    },
    'swedish': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ŋ', 'f', 'v', 's', 'ɧ', 'ɕ', 'h', 'r', 'l', 'j'],
        'vowels': ['i', 'y', 'ʉ', 'u', 'e', 'ø', 'o', 'ɛ', 'œ', 'ɔ', 'a', 'ɑ'],
        'description': 'Swedish phonology'
    },
    'turkish': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'tʃ', 'dʒ', 'm', 'n', 'f', 'v', 's', 'z', 'ʃ', 'ʒ', 'h', 'r', 'l', 'j'],
        'vowels': ['i', 'y', 'ɯ', 'u', 'e', 'ø', 'o', 'a'],
        'description': 'Turkish-style with vowel harmony'
    },
    'welsh': {
        'consonants': ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ŋ', 'f', 'v', 'θ', 'ð', 's', 'ʃ', 'x', 'h', 'tʃ', 'dʒ', 'r', 'r̥', 'l', 'ɬ', 'j', 'w'],
        'vowels': ['i', 'ɨ', 'u', 'e', 'ə', 'o', 'a'],
        'description': 'Welsh phonology with lateral fricative'
    },
    'zulu': {
        'consonants': ['p', 'pʰ', 'b', 't', 'tʰ', 'd', 'k', 'kʰ', 'g', 'ǀ', 'ǃ', 'ǁ', 'm', 'n', 'ɲ', 'ŋ', 'f', 'v', 's', 'z', 'ʃ', 'h', 'ɦ', 'r', 'l', 'j', 'w'],
        'vowels': ['a', 'e', 'i', 'o', 'u'],
        'description': 'Zulu-style with clicks'
    },
}

# Common phoneme sets for random selection (weighted by cross-linguistic frequency)
COMMON_CONSONANTS = ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ŋ', 'f', 'v', 's', 'z', 'ʃ', 'h', 'r', 'l', 'j', 'w']
COMMON_VOWELS = ['a', 'e', 'i', 'o', 'u']

# Phoneme frequency weights (higher = more common cross-linguistically)
CONSONANT_FREQUENCY = {
    # Very common
    'm': 10, 'n': 10, 'p': 9, 't': 10, 'k': 10, 'b': 8, 'd': 8, 'g': 7,
    's': 9, 'h': 8, 'j': 9, 'w': 8, 'l': 9, 'r': 8,
    # Common
    'f': 6, 'ŋ': 6, 'ʃ': 5, 'tʃ': 5, 'dʒ': 4,
    # Less common
    'v': 4, 'z': 4, 'ʒ': 3, 'θ': 2, 'ð': 2, 'x': 4, 'ɣ': 3,
    'ɲ': 4, 'ʎ': 3, 'ɾ': 5, 'ʔ': 4, 'q': 2,
    # Uncommon
    'ç': 2, 'ʝ': 1, 'χ': 2, 'ʁ': 2, 'ħ': 1, 'ʕ': 1,
    'ʈ': 2, 'ɖ': 2, 'ɳ': 2, 'ʂ': 2, 'ʐ': 1,
    'c': 2, 'ɟ': 1, 'ɢ': 1, 'ɴ': 1,
    # Rare
    'ɸ': 1, 'β': 1, 'ɬ': 1, 'ɮ': 1, 'ʙ': 1, 'ʀ': 2,
}

VOWEL_FREQUENCY = {
    'a': 10, 'i': 10, 'u': 9, 'e': 8, 'o': 8,
    'ɛ': 5, 'ɔ': 5, 'ə': 6,
    'æ': 3, 'ʌ': 3, 'ɪ': 4, 'ʊ': 4,
    'y': 3, 'ø': 2, 'œ': 2,
    'ɨ': 2, 'ʉ': 1, 'ɯ': 2, 'ɤ': 1,
    'ɑ': 4, 'ɒ': 2,
}

# =============================================================================
# TONE MARKERS
# =============================================================================

TONES = {
    'extra_high': '˥',  # or ⁵
    'high': '˦',        # or ⁴
    'mid': '˧',         # or ³
    'low': '˨',         # or ²
    'extra_low': '˩',   # or ¹
    'rising': '˩˥',     # or ³⁵
    'falling': '˥˩',    # or ⁵¹
}

TONE_DIACRITICS = {
    'extra_high': '\u030b',  # ̋ double acute
    'high': '\u0301',        # ́ acute
    'mid': '\u0304',         # ̄ macron
    'low': '\u0300',         # ̀ grave
    'extra_low': '\u030f',   # ̏ double grave
    'rising': '\u030c',      # ̌ caron
    'falling': '\u0302',     # ̂ circumflex
}

# =============================================================================
# PLACES AND MANNERS OF ARTICULATION (for IPA chart generation)
# =============================================================================

PLACES_OF_ARTICULATION = [
    'bilabial', 'labiodental', 'dental', 'alveolar', 'postalveolar',
    'retroflex', 'palatal', 'velar', 'uvular', 'pharyngeal', 'glottal'
]

MANNERS_OF_ARTICULATION = [
    'plosive', 'nasal', 'trill', 'tap', 'fricative', 
    'lateral fricative', 'approximant', 'lateral approximant'
]
