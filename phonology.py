"""
Phonology Module - Handles phoneme selection, syllable structure, and sound changes
"""

import random
from typing import List, Dict, Set, Tuple, Optional
from dataclasses import dataclass, field
from enum import Enum

from ipa_data import (
    ALL_CONSONANTS, VOWELS, LONG_VOWELS, DIPHTHONGS,
    LANGUAGE_PRESETS, DEFAULT_SPELLING,
    CONSONANT_FREQUENCY, VOWEL_FREQUENCY,
    COMMON_CONSONANTS, COMMON_VOWELS, TONES, TONE_DIACRITICS
)


class FrequencyDropoff(Enum):
    """Controls how phoneme frequency drops off"""
    FAST = "fast"       # First phonemes much more common
    MEDIUM = "medium"   # Moderate dropoff
    EQUIPROBABLE = "equiprobable"  # All equally likely


@dataclass
class SyllableStructure:
    """Defines permissible syllable patterns"""
    word_initial_consonants: List[str] = field(default_factory=list)
    word_initial_clusters: List[str] = field(default_factory=list)
    mid_word_consonants: List[str] = field(default_factory=list)
    mid_word_clusters: List[str] = field(default_factory=list)
    word_final_consonants: List[str] = field(default_factory=list)
    word_final_clusters: List[str] = field(default_factory=list)
    max_onset_length: int = 2  # Max consonants before vowel
    max_coda_length: int = 2   # Max consonants after vowel
    vowel_initial_allowed: bool = True
    vowel_final_allowed: bool = True
    vowel_initial_probability: float = 0.2
    vowel_final_probability: float = 0.5


@dataclass
class SoundChange:
    """Represents a sound change rule"""
    target: str           # What to change (can use wildcard classes)
    replacement: str      # What to change it to
    environment: str = "" # Where the change occurs (e.g., "_k" = before k)
    
    def __str__(self):
        if self.environment:
            return f"{self.target} > {self.replacement} / {self.environment}"
        return f"{self.target} > {self.replacement}"


@dataclass
class PhonologySystem:
    """Complete phonological system for a language"""
    consonants: List[str] = field(default_factory=list)
    vowels: List[str] = field(default_factory=list)
    diphthongs: List[str] = field(default_factory=list)
    syllable_structure: SyllableStructure = field(default_factory=SyllableStructure)
    illegal_combinations: Set[str] = field(default_factory=set)
    sound_changes: List[SoundChange] = field(default_factory=list)
    frequency_dropoff: FrequencyDropoff = FrequencyDropoff.MEDIUM
    tones: List[str] = field(default_factory=list)
    tone_representation: str = "diacritics"  # or "letters" or "numbers"
    stress_pattern: str = "penultimate"  # or "initial", "final", "antepenultimate"
    
    def get_all_vowels(self) -> List[str]:
        """Get all vowels including diphthongs"""
        return self.vowels + self.diphthongs


class PhonologyGenerator:
    """Generates phonological systems for conlangs"""
    
    def __init__(self, seed: Optional[int] = None):
        if seed is not None:
            random.seed(seed)
        self.seed = seed
    
    def generate_random_phonology(
        self,
        num_consonants: int = 20,
        num_vowels: int = 7,
        include_diphthongs: bool = True,
        include_long_vowels: bool = False,
        include_tones: bool = False,
        frequency_dropoff: FrequencyDropoff = FrequencyDropoff.MEDIUM
    ) -> PhonologySystem:
        """Generate a random but naturalistic phonology"""
        
        # Select consonants weighted by cross-linguistic frequency
        consonants = self._select_weighted_phonemes(
            list(CONSONANT_FREQUENCY.keys()),
            CONSONANT_FREQUENCY,
            num_consonants,
            frequency_dropoff
        )
        
        # Select vowels
        vowels = self._select_weighted_phonemes(
            list(VOWEL_FREQUENCY.keys()),
            VOWEL_FREQUENCY,
            num_vowels,
            frequency_dropoff
        )
        
        # Optionally add long vowels
        if include_long_vowels:
            long_vowels = [v + 'ː' for v in vowels if v + 'ː' in LONG_VOWELS]
            vowels.extend(long_vowels[:len(vowels) // 2])  # Add some long vowels
        
        # Optionally add diphthongs
        diphthongs = []
        if include_diphthongs:
            possible_diphthongs = list(DIPHTHONGS.keys())
            num_diphthongs = random.randint(2, min(5, len(possible_diphthongs)))
            diphthongs = random.sample(possible_diphthongs, num_diphthongs)
        
        # Generate syllable structure
        syllable_structure = self._generate_syllable_structure(consonants)
        
        # Generate illegal combinations
        illegal = self._generate_illegal_combinations(consonants, vowels)
        
        # Optionally add tones
        tones = []
        if include_tones:
            num_tones = random.choice([2, 3, 4, 5])
            tone_options = list(TONES.keys())
            tones = random.sample(tone_options, num_tones)
        
        # Generate some random sound changes
        sound_changes = self._generate_sound_changes(consonants, vowels)
        
        return PhonologySystem(
            consonants=consonants,
            vowels=vowels,
            diphthongs=diphthongs,
            syllable_structure=syllable_structure,
            illegal_combinations=illegal,
            sound_changes=sound_changes,
            frequency_dropoff=frequency_dropoff,
            tones=tones,
            stress_pattern=random.choice([
                "initial", "final", "penultimate", "antepenultimate"
            ])
        )
    
    def from_preset(self, preset_name: str) -> PhonologySystem:
        """Create phonology from a language preset"""
        if preset_name.lower() not in LANGUAGE_PRESETS:
            raise ValueError(f"Unknown preset: {preset_name}. "
                           f"Available: {list(LANGUAGE_PRESETS.keys())}")
        
        preset = LANGUAGE_PRESETS[preset_name.lower()]
        consonants = preset['consonants'].copy()
        vowels = preset['vowels'].copy()
        
        # Separate long vowels and regular vowels
        regular_vowels = [v for v in vowels if 'ː' not in v]
        long_vowels = [v for v in vowels if 'ː' in v]
        
        syllable_structure = self._generate_syllable_structure(consonants)
        illegal = self._generate_illegal_combinations(consonants, regular_vowels)
        
        return PhonologySystem(
            consonants=consonants,
            vowels=regular_vowels + long_vowels,
            diphthongs=[],
            syllable_structure=syllable_structure,
            illegal_combinations=illegal,
            sound_changes=[],
            frequency_dropoff=FrequencyDropoff.MEDIUM
        )
    
    def from_custom(
        self,
        consonants: List[str],
        vowels: List[str],
        diphthongs: Optional[List[str]] = None
    ) -> PhonologySystem:
        """Create phonology from custom phoneme lists"""
        syllable_structure = self._generate_syllable_structure(consonants)
        illegal = self._generate_illegal_combinations(consonants, vowels)
        
        return PhonologySystem(
            consonants=consonants,
            vowels=vowels,
            diphthongs=diphthongs or [],
            syllable_structure=syllable_structure,
            illegal_combinations=illegal,
            sound_changes=[],
            frequency_dropoff=FrequencyDropoff.MEDIUM
        )
    
    def _select_weighted_phonemes(
        self,
        phonemes: List[str],
        weights: Dict[str, int],
        count: int,
        dropoff: FrequencyDropoff
    ) -> List[str]:
        """Select phonemes weighted by frequency"""
        
        if dropoff == FrequencyDropoff.EQUIPROBABLE:
            return random.sample(phonemes, min(count, len(phonemes)))
        
        # Sort by weight
        sorted_phonemes = sorted(phonemes, key=lambda p: weights.get(p, 1), reverse=True)
        
        selected = []
        for i, phoneme in enumerate(sorted_phonemes):
            if len(selected) >= count:
                break
            
            base_weight = weights.get(phoneme, 1)
            
            # Apply dropoff
            if dropoff == FrequencyDropoff.FAST:
                weight = base_weight * (0.7 ** i)
            else:  # MEDIUM
                weight = base_weight * (0.85 ** i)
            
            # Higher weight = higher chance of inclusion
            if random.random() < (weight / 10):
                selected.append(phoneme)
        
        # Ensure minimum selection
        while len(selected) < min(count, len(phonemes)):
            remaining = [p for p in sorted_phonemes if p not in selected]
            if remaining:
                selected.append(random.choice(remaining))
            else:
                break
        
        return selected[:count]
    
    def _generate_syllable_structure(self, consonants: List[str]) -> SyllableStructure:
        """Generate syllable structure rules"""
        
        # Classify consonants by sonority for cluster generation
        stops = [c for c in consonants if c in ['p', 'b', 't', 'd', 'k', 'g', 'q', 'ʔ']]
        fricatives = [c for c in consonants if c in ['f', 'v', 's', 'z', 'ʃ', 'ʒ', 'θ', 'ð', 'x', 'ɣ', 'h']]
        nasals = [c for c in consonants if c in ['m', 'n', 'ŋ', 'ɲ', 'ɳ']]
        liquids = [c for c in consonants if c in ['l', 'r', 'ɾ', 'ɹ', 'ʀ', 'ɭ', 'ʎ']]
        glides = [c for c in consonants if c in ['j', 'w', 'ɥ']]
        
        # Word initial: all single consonants allowed
        word_initial = consonants.copy()
        
        # Generate initial clusters (stop/fricative + liquid/glide)
        initial_clusters = []
        for c1 in stops + fricatives[:len(fricatives)//2]:
            for c2 in liquids + glides:
                if c1 != c2:
                    initial_clusters.append(c1 + c2)
        
        # Limit clusters
        if initial_clusters:
            initial_clusters = random.sample(
                initial_clusters, 
                min(len(initial_clusters), random.randint(5, 15))
            )
        
        # Mid-word consonants: all allowed
        mid_word = consonants.copy()
        
        # Mid-word clusters: more permissive
        mid_clusters = initial_clusters.copy()
        # Add nasal + stop clusters
        for n in nasals:
            for s in stops:
                mid_clusters.append(n + s)
        
        # Word final consonants: typically more restricted
        word_final = stops + fricatives + nasals + liquids
        word_final = [c for c in word_final if c in consonants]
        
        # Final clusters: even more restricted
        final_clusters = []
        for l in liquids:
            for s in stops + fricatives[:3]:
                if l in consonants and s in consonants:
                    final_clusters.append(l + s)
        
        return SyllableStructure(
            word_initial_consonants=word_initial,
            word_initial_clusters=initial_clusters,
            mid_word_consonants=mid_word,
            mid_word_clusters=mid_clusters,
            word_final_consonants=word_final,
            word_final_clusters=final_clusters[:10] if final_clusters else [],
            max_onset_length=random.choice([1, 2, 2, 3]),
            max_coda_length=random.choice([1, 1, 2, 2]),
            vowel_initial_probability=random.uniform(0.1, 0.3),
            vowel_final_probability=random.uniform(0.3, 0.7)
        )
    
    def _generate_illegal_combinations(
        self, 
        consonants: List[str], 
        vowels: List[str]
    ) -> Set[str]:
        """Generate phonotactically illegal combinations"""
        illegal = set()
        
        # Common illegal sequences
        # Same consonant twice
        for c in consonants:
            illegal.add(c + c)
        
        # Glide + similar vowel
        if 'j' in consonants and 'i' in vowels:
            illegal.add('ij')
            illegal.add('ji')
        if 'w' in consonants and 'u' in vowels:
            illegal.add('uw')
            illegal.add('wu')
        
        # Two stops in sequence (often)
        stops = [c for c in consonants if c in ['p', 'b', 't', 'd', 'k', 'g']]
        for s1 in stops:
            for s2 in stops:
                if s1 != s2 and random.random() < 0.5:
                    illegal.add(s1 + s2)
        
        return illegal
    
    def _generate_sound_changes(
        self,
        consonants: List[str],
        vowels: List[str]
    ) -> List[SoundChange]:
        """Generate realistic sound change rules"""
        changes = []
        
        # Possible sound changes
        possible_changes = []
        
        # Voicing assimilation
        if 'p' in consonants and 'b' in consonants:
            possible_changes.append(SoundChange('p', 'b', 'V_V'))
        if 't' in consonants and 'd' in consonants:
            possible_changes.append(SoundChange('t', 'd', 'V_V'))
        if 'k' in consonants and 'g' in consonants:
            possible_changes.append(SoundChange('k', 'g', 'V_V'))
        
        # Word-final devoicing
        if 'b' in consonants:
            possible_changes.append(SoundChange('b', 'p', '_#'))
        if 'd' in consonants:
            possible_changes.append(SoundChange('d', 't', '_#'))
        if 'g' in consonants:
            possible_changes.append(SoundChange('g', 'k', '_#'))
        
        # Palatalization before front vowels
        front_vowels = [v for v in vowels if v in ['i', 'e', 'ɪ', 'ɛ']]
        if front_vowels:
            if 'k' in consonants and 'tʃ' in consonants:
                possible_changes.append(SoundChange('k', 'tʃ', f'_[{",".join(front_vowels)}]'))
            if 'g' in consonants and 'dʒ' in consonants:
                possible_changes.append(SoundChange('g', 'dʒ', f'_[{",".join(front_vowels)}]'))
        
        # Vowel changes
        if 'a' in vowels and 'e' in vowels:
            possible_changes.append(SoundChange('a', 'e', '_C#'))
        
        # Select a few random changes
        if possible_changes:
            num_changes = random.randint(0, min(3, len(possible_changes)))
            changes = random.sample(possible_changes, num_changes)
        
        return changes
    
    def apply_sound_changes(self, word: str, changes: List[SoundChange]) -> str:
        """Apply sound changes to a word"""
        result = word
        
        for change in changes:
            result = self._apply_single_change(result, change)
        
        return result
    
    def _apply_single_change(self, word: str, change: SoundChange) -> str:
        """Apply a single sound change to a word"""
        if not change.environment:
            # Simple replacement
            return word.replace(change.target, change.replacement)
        
        result = list(word)
        target_len = len(change.target)
        
        for i in range(len(word) - target_len + 1):
            if word[i:i+target_len] == change.target:
                if self._matches_environment(word, i, change.environment):
                    result[i:i+target_len] = list(change.replacement)
        
        return ''.join(result)
    
    def _matches_environment(self, word: str, pos: int, env: str) -> bool:
        """Check if position matches environment specification"""
        # Parse environment
        # _# = word final
        # #_ = word initial
        # V_V = between vowels
        # _C = before consonant
        
        if env == '_#':
            return pos == len(word) - 1
        elif env == '#_':
            return pos == 0
        elif env == 'V_V':
            if pos == 0 or pos == len(word) - 1:
                return False
            prev_char = word[pos - 1]
            next_char = word[pos + 1] if pos + 1 < len(word) else ''
            return prev_char in VOWELS and next_char in VOWELS
        
        return False


def get_phoneme_description(phoneme: str) -> str:
    """Get the linguistic description of a phoneme"""
    if phoneme in ALL_CONSONANTS:
        return ALL_CONSONANTS[phoneme]['description']
    elif phoneme in VOWELS:
        return VOWELS[phoneme]['description']
    elif phoneme in LONG_VOWELS:
        return LONG_VOWELS[phoneme]['description']
    elif phoneme in DIPHTHONGS:
        return DIPHTHONGS[phoneme]['description']
    return "unknown phoneme"
