"""
Vocabulary Module - Generates conlang words from phonology rules
"""

import random
from typing import List, Dict, Tuple, Optional, Set
from dataclasses import dataclass, field

from phonology import PhonologySystem, FrequencyDropoff
from ipa_data import DEFAULT_SPELLING, VOWELS, ALL_CONSONANTS


@dataclass
class ConlangWord:
    """Represents a word in the constructed language"""
    english: str
    part_of_speech: str
    ipa: str
    spelling: str
    derived_from: Optional[str] = None
    derivation_type: Optional[str] = None
    notes: str = ""
    
    def __str__(self):
        return f"{self.spelling} /{self.ipa}/ - {self.english} ({self.part_of_speech})"


@dataclass  
class Affix:
    """Represents a morphological affix"""
    ipa: str
    spelling: str
    affix_type: str  # prefix, suffix, infix, circumfix
    function: str    # e.g., "plural", "past_tense", "DOER"
    applies_to: List[str] = field(default_factory=list)  # parts of speech
    
    def __str__(self):
        if self.affix_type == 'prefix':
            return f"{self.spelling}-"
        elif self.affix_type == 'suffix':
            return f"-{self.spelling}"
        return self.spelling


class VocabularyGenerator:
    """Generates vocabulary for a conlang"""
    
    def __init__(self, phonology: PhonologySystem, seed: Optional[int] = None):
        self.phonology = phonology
        self.spelling_rules: Dict[str, str] = DEFAULT_SPELLING.copy()
        self.custom_spelling: Dict[str, str] = {}
        self.generated_words: Set[str] = set()  # Track to avoid duplicates
        
        if seed is not None:
            random.seed(seed)
    
    def set_custom_spelling(self, rules: Dict[str, str]):
        """Set custom spelling rules (IPA -> spelling)"""
        self.custom_spelling = rules
    
    def generate_word(
        self,
        min_syllables: int = 1,
        max_syllables: int = 3,
        avoid_duplicates: bool = True
    ) -> Tuple[str, str]:
        """
        Generate a random word following phonology rules.
        Returns (ipa, spelling)
        """
        max_attempts = 100
        
        for _ in range(max_attempts):
            num_syllables = random.randint(min_syllables, max_syllables)
            ipa = self._generate_word_ipa(num_syllables)
            
            # Check for illegal combinations
            if self._has_illegal_combination(ipa):
                continue
            
            # Apply sound changes
            ipa = self._apply_sound_changes(ipa)
            
            # Check for duplicates
            if avoid_duplicates and ipa in self.generated_words:
                continue
            
            # Generate spelling
            spelling = self._ipa_to_spelling(ipa)
            
            self.generated_words.add(ipa)
            return ipa, spelling
        
        # Fallback: generate anyway
        num_syllables = random.randint(min_syllables, max_syllables)
        ipa = self._generate_word_ipa(num_syllables)
        spelling = self._ipa_to_spelling(ipa)
        return ipa, spelling
    
    def _generate_word_ipa(self, num_syllables: int) -> str:
        """Generate IPA for a word with given syllables"""
        syllables = []
        struct = self.phonology.syllable_structure
        
        for i in range(num_syllables):
            syllable = ""
            
            # Onset (initial consonant(s))
            if i == 0:
                # Word-initial position
                if random.random() > struct.vowel_initial_probability:
                    onset = self._select_onset(is_initial=True)
                    syllable += onset
            else:
                # Mid-word position
                onset = self._select_onset(is_initial=False)
                syllable += onset
            
            # Nucleus (vowel)
            syllable += self._select_vowel()
            
            # Coda (final consonant(s))
            if i == num_syllables - 1:
                # Word-final position
                if random.random() > struct.vowel_final_probability:
                    coda = self._select_coda(is_final=True)
                    syllable += coda
            elif random.random() < 0.3:
                # Mid-word coda (less common)
                coda = self._select_coda(is_final=False)
                syllable += coda
            
            syllables.append(syllable)
        
        return ''.join(syllables)
    
    def _select_onset(self, is_initial: bool) -> str:
        """Select consonant(s) for syllable onset"""
        struct = self.phonology.syllable_structure
        
        if is_initial:
            consonants = struct.word_initial_consonants or self.phonology.consonants
            clusters = struct.word_initial_clusters
        else:
            consonants = struct.mid_word_consonants or self.phonology.consonants
            clusters = struct.mid_word_clusters
        
        # Decide: single consonant or cluster
        use_cluster = clusters and random.random() < 0.2
        
        if use_cluster:
            return self._weighted_choice(clusters)
        elif consonants:
            return self._weighted_choice(consonants)
        return ""
    
    def _select_coda(self, is_final: bool) -> str:
        """Select consonant(s) for syllable coda"""
        struct = self.phonology.syllable_structure
        
        if is_final:
            consonants = struct.word_final_consonants or self.phonology.consonants
            clusters = struct.word_final_clusters
        else:
            consonants = struct.mid_word_consonants or self.phonology.consonants
            clusters = struct.mid_word_clusters
        
        # Decide: single consonant or cluster
        use_cluster = clusters and random.random() < 0.15
        
        if use_cluster:
            return self._weighted_choice(clusters)
        elif consonants:
            return self._weighted_choice(consonants)
        return ""
    
    def _select_vowel(self) -> str:
        """Select a vowel (including diphthongs)"""
        all_vowels = self.phonology.get_all_vowels()
        
        if not all_vowels:
            all_vowels = ['a', 'e', 'i', 'o', 'u']
        
        # Diphthongs are less common
        if self.phonology.diphthongs and random.random() < 0.15:
            return random.choice(self.phonology.diphthongs)
        
        return self._weighted_choice(self.phonology.vowels or all_vowels)
    
    def _weighted_choice(self, items: List[str]) -> str:
        """Choose item with frequency-based weighting"""
        if not items:
            return ""
        
        dropoff = self.phonology.frequency_dropoff
        
        if dropoff == FrequencyDropoff.EQUIPROBABLE:
            return random.choice(items)
        
        # Apply weighting
        weights = []
        for i, item in enumerate(items):
            if dropoff == FrequencyDropoff.FAST:
                weight = 0.6 ** i
            else:  # MEDIUM
                weight = 0.8 ** i
            weights.append(max(weight, 0.1))
        
        total = sum(weights)
        weights = [w / total for w in weights]
        
        return random.choices(items, weights=weights, k=1)[0]
    
    def _has_illegal_combination(self, word: str) -> bool:
        """Check if word contains illegal phoneme combinations"""
        for combo in self.phonology.illegal_combinations:
            if combo in word:
                return True
        return False
    
    def _apply_sound_changes(self, word: str) -> str:
        """Apply sound change rules to word"""
        result = word
        
        for change in self.phonology.sound_changes:
            # Simple replacement for now
            if not change.environment:
                result = result.replace(change.target, change.replacement)
        
        return result
    
    def _ipa_to_spelling(self, ipa: str) -> str:
        """Convert IPA to spelling using rules"""
        spelling = ipa
        
        # Apply custom rules first (they take priority)
        all_rules = {**self.spelling_rules, **self.custom_spelling}
        
        # Sort by length (longer sequences first to avoid partial matches)
        sorted_rules = sorted(all_rules.items(), key=lambda x: len(x[0]), reverse=True)
        
        for ipa_char, spell_char in sorted_rules:
            spelling = spelling.replace(ipa_char, spell_char)
        
        return spelling
    
    def generate_affix(
        self,
        affix_type: str = 'suffix',
        max_length: int = 2
    ) -> Tuple[str, str]:
        """Generate a morphological affix"""
        if affix_type in ['prefix', 'suffix']:
            # Generate short syllable
            ipa = ""
            
            # Consonant
            if self.phonology.consonants and random.random() < 0.7:
                ipa += random.choice(self.phonology.consonants)
            
            # Vowel
            if self.phonology.vowels:
                ipa += random.choice(self.phonology.vowels)
            
            # Maybe another consonant for suffix
            if affix_type == 'suffix' and random.random() < 0.3:
                struct = self.phonology.syllable_structure
                finals = struct.word_final_consonants or self.phonology.consonants
                if finals:
                    ipa += random.choice(finals)
            
            spelling = self._ipa_to_spelling(ipa)
            return ipa, spelling
        
        return "", ""


class DictionaryBuilder:
    """Builds a complete dictionary for the conlang"""
    
    def __init__(
        self,
        phonology: PhonologySystem,
        seed: Optional[int] = None
    ):
        self.phonology = phonology
        self.vocab_gen = VocabularyGenerator(phonology, seed)
        self.dictionary: Dict[str, ConlangWord] = {}
        self.affixes: Dict[str, Affix] = {}
        self.seed = seed
    
    def set_spelling_rules(self, rules: Dict[str, str]):
        """Set custom spelling rules"""
        self.vocab_gen.set_custom_spelling(rules)
    
    def add_word(
        self,
        english: str,
        pos: str,
        min_syllables: int = 1,
        max_syllables: int = 3,
        custom_ipa: Optional[str] = None
    ) -> ConlangWord:
        """Add a word to the dictionary"""
        
        if custom_ipa:
            ipa = custom_ipa
            spelling = self.vocab_gen._ipa_to_spelling(ipa)
        else:
            # Adjust syllable count based on English word length
            eng_syllables = self._count_english_syllables(english)
            min_syl = max(1, eng_syllables - 1)
            max_syl = min(4, eng_syllables + 1)
            ipa, spelling = self.vocab_gen.generate_word(min_syl, max_syl)
        
        word = ConlangWord(
            english=english,
            part_of_speech=pos,
            ipa=ipa,
            spelling=spelling
        )
        
        self.dictionary[english.lower()] = word
        return word
    
    def add_words_from_list(
        self,
        words: List[Tuple[str, str]],
        show_progress: bool = False
    ) -> List[ConlangWord]:
        """Add multiple words from (english, pos) tuples"""
        results = []
        total = len(words)
        
        for i, (english, pos) in enumerate(words):
            if show_progress and (i + 1) % 50 == 0:
                print(f"  Generated {i + 1}/{total} words...")
            
            word = self.add_word(english, pos)
            results.append(word)
        
        return results
    
    def generate_affix(
        self,
        function: str,
        affix_type: str = 'suffix',
        applies_to: Optional[List[str]] = None
    ) -> Affix:
        """Generate and store an affix"""
        ipa, spelling = self.vocab_gen.generate_affix(affix_type)
        
        affix = Affix(
            ipa=ipa,
            spelling=spelling,
            affix_type=affix_type,
            function=function,
            applies_to=applies_to or []
        )
        
        self.affixes[function] = affix
        return affix
    
    def create_derived_word(
        self,
        base_word: ConlangWord,
        affix: Affix,
        new_english: str,
        new_pos: str
    ) -> ConlangWord:
        """Create a derived word by applying an affix"""
        
        if affix.affix_type == 'prefix':
            ipa = affix.ipa + base_word.ipa
            spelling = affix.spelling + base_word.spelling
        elif affix.affix_type == 'suffix':
            ipa = base_word.ipa + affix.ipa
            spelling = base_word.spelling + affix.spelling
        else:
            ipa = base_word.ipa + affix.ipa
            spelling = base_word.spelling + affix.spelling
        
        derived = ConlangWord(
            english=new_english,
            part_of_speech=new_pos,
            ipa=ipa,
            spelling=spelling,
            derived_from=base_word.english,
            derivation_type=affix.function
        )
        
        self.dictionary[new_english.lower()] = derived
        return derived
    
    def _count_english_syllables(self, word: str) -> int:
        """Rough estimate of syllables in English word"""
        word = word.lower()
        vowels = 'aeiouy'
        count = 0
        prev_is_vowel = False
        
        for char in word:
            is_vowel = char in vowels
            if is_vowel and not prev_is_vowel:
                count += 1
            prev_is_vowel = is_vowel
        
        # Adjust for silent e
        if word.endswith('e') and count > 1:
            count -= 1
        
        return max(1, count)
    
    def get_word(self, english: str) -> Optional[ConlangWord]:
        """Look up a word by English meaning"""
        return self.dictionary.get(english.lower())
    
    def get_all_words(self) -> List[ConlangWord]:
        """Get all words sorted alphabetically by spelling"""
        return sorted(self.dictionary.values(), key=lambda w: w.spelling)
    
    def get_words_by_pos(self, pos: str) -> List[ConlangWord]:
        """Get all words of a specific part of speech"""
        return [w for w in self.dictionary.values() if w.part_of_speech == pos]
    
    def export_dictionary(self) -> Dict:
        """Export dictionary as serializable dict"""
        return {
            'words': [
                {
                    'english': w.english,
                    'pos': w.part_of_speech,
                    'ipa': w.ipa,
                    'spelling': w.spelling,
                    'derived_from': w.derived_from,
                    'derivation_type': w.derivation_type,
                }
                for w in self.dictionary.values()
            ],
            'affixes': [
                {
                    'ipa': a.ipa,
                    'spelling': a.spelling,
                    'type': a.affix_type,
                    'function': a.function,
                    'applies_to': a.applies_to,
                }
                for a in self.affixes.values()
            ]
        }
