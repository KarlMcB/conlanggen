"""
Grammar Module - Handles word order, noun genders, pronouns, verb conjugation
"""

import random
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum


class WordOrder(Enum):
    """Basic word order types"""
    SVO = "SVO"  # Subject-Verb-Object (English, Chinese)
    SOV = "SOV"  # Subject-Object-Verb (Japanese, Korean, Latin)
    VSO = "VSO"  # Verb-Subject-Object (Welsh, Arabic)
    VOS = "VOS"  # Verb-Object-Subject (Malagasy)
    OVS = "OVS"  # Object-Verb-Subject (rare)
    OSV = "OSV"  # Object-Subject-Verb (very rare)


class AdjectiveOrder(Enum):
    """Adjective placement relative to noun"""
    BEFORE = "before"  # adjective noun (English)
    AFTER = "after"    # noun adjective (Spanish, French)


class PossessiveOrder(Enum):
    """Possessive placement"""
    POSSESSOR_POSSESSED = "possessor-possessed"  # John's book
    POSSESSED_POSSESSOR = "possessed-possessor"  # book of John


class AdpositionType(Enum):
    """Prepositions vs postpositions"""
    PREPOSITION = "preposition"    # in the house
    POSTPOSITION = "postposition"  # house in (Japanese style)


@dataclass
class NounGender:
    """Represents a grammatical gender"""
    name: str
    abbreviation: str
    description: str = ""
    example_nouns: List[str] = field(default_factory=list)


@dataclass
class NounCase:
    """Represents a grammatical case"""
    name: str
    abbreviation: str
    function: str
    affix_ipa: str = ""
    affix_spelling: str = ""


@dataclass
class PronounEntry:
    """A single pronoun form"""
    person: str      # 1st, 2nd, 3rd
    number: str      # singular, plural, dual
    gender: str      # masculine, feminine, neuter, common
    case: str        # nominative, accusative, etc.
    ipa: str
    spelling: str
    english: str


@dataclass
class VerbConjugation:
    """Verb conjugation entry"""
    tense: str
    aspect: str
    mood: str
    person: str
    number: str
    affix_ipa: str
    affix_spelling: str
    affix_type: str = "suffix"  # prefix, suffix, circumfix


@dataclass
class GrammarSystem:
    """Complete grammatical system for a language"""
    # Word order
    word_order: WordOrder = WordOrder.SVO
    adjective_order: AdjectiveOrder = AdjectiveOrder.BEFORE
    determiner_order: AdjectiveOrder = AdjectiveOrder.BEFORE
    possessive_order: PossessiveOrder = PossessiveOrder.POSSESSOR_POSSESSED
    adposition_type: AdpositionType = AdpositionType.PREPOSITION
    
    # Noun system
    genders: List[NounGender] = field(default_factory=list)
    cases: List[NounCase] = field(default_factory=list)
    has_articles: bool = True
    has_plural: bool = True
    plural_affix_ipa: str = ""
    plural_affix_spelling: str = ""
    
    # Pronoun system
    pronouns: List[PronounEntry] = field(default_factory=list)
    
    # Verb system
    verb_conjugations: List[VerbConjugation] = field(default_factory=list)
    tenses: List[str] = field(default_factory=list)
    aspects: List[str] = field(default_factory=list)
    moods: List[str] = field(default_factory=list)


class GrammarGenerator:
    """Generates grammatical systems for conlangs"""
    
    def __init__(self, vocab_generator, seed: Optional[int] = None):
        self.vocab_gen = vocab_generator
        if seed is not None:
            random.seed(seed)
    
    def generate_random_grammar(self) -> GrammarSystem:
        """Generate a complete random grammar system"""
        grammar = GrammarSystem()
        
        # Word order
        grammar.word_order = random.choice(list(WordOrder))
        grammar.adjective_order = random.choice(list(AdjectiveOrder))
        grammar.determiner_order = random.choice(list(AdjectiveOrder))
        grammar.possessive_order = random.choice(list(PossessiveOrder))
        grammar.adposition_type = random.choice(list(AdpositionType))
        
        # Noun genders
        grammar.genders = self._generate_genders()
        
        # Noun cases
        grammar.cases = self._generate_cases()
        
        # Plural marking
        grammar.has_plural = True
        ipa, spelling = self.vocab_gen.generate_affix('suffix')
        grammar.plural_affix_ipa = ipa
        grammar.plural_affix_spelling = spelling
        
        # Articles
        grammar.has_articles = random.choice([True, True, False])
        
        # Pronouns
        grammar.pronouns = self._generate_pronouns(grammar.genders, grammar.cases)
        
        # Verb system
        grammar.tenses = self._select_tenses()
        grammar.aspects = self._select_aspects()
        grammar.moods = self._select_moods()
        grammar.verb_conjugations = self._generate_conjugations(grammar)
        
        return grammar
    
    def _generate_genders(self) -> List[NounGender]:
        """Generate noun gender system"""
        gender_systems = [
            # No gender
            [],
            # Animate/Inanimate
            [
                NounGender("animate", "AN", "living things"),
                NounGender("inanimate", "INAN", "non-living things"),
            ],
            # Masculine/Feminine
            [
                NounGender("masculine", "M", "masculine gender"),
                NounGender("feminine", "F", "feminine gender"),
            ],
            # Masculine/Feminine/Neuter
            [
                NounGender("masculine", "M", "masculine gender"),
                NounGender("feminine", "F", "feminine gender"),
                NounGender("neuter", "N", "neuter gender"),
            ],
            # Common/Neuter (like Swedish)
            [
                NounGender("common", "C", "common gender"),
                NounGender("neuter", "N", "neuter gender"),
            ],
        ]
        
        return random.choice(gender_systems)
    
    def _generate_cases(self) -> List[NounCase]:
        """Generate noun case system"""
        # All possible cases
        all_cases = [
            NounCase("nominative", "NOM", "subject"),
            NounCase("accusative", "ACC", "direct object"),
            NounCase("genitive", "GEN", "possession"),
            NounCase("dative", "DAT", "indirect object"),
            NounCase("ablative", "ABL", "motion away from"),
            NounCase("locative", "LOC", "location"),
            NounCase("instrumental", "INS", "means/instrument"),
            NounCase("vocative", "VOC", "direct address"),
        ]
        
        # Select number of cases (weighted toward fewer)
        num_cases = random.choices(
            [0, 2, 3, 4, 5, 6],
            weights=[0.2, 0.3, 0.2, 0.15, 0.1, 0.05]
        )[0]
        
        if num_cases == 0:
            return []
        
        # Always include nominative and accusative if we have cases
        selected = [all_cases[0], all_cases[1]]
        
        if num_cases > 2:
            remaining = all_cases[2:]
            random.shuffle(remaining)
            selected.extend(remaining[:num_cases - 2])
        
        # Generate affixes for each case
        for case in selected:
            if case.name != "nominative":  # Nominative often unmarked
                ipa, spelling = self.vocab_gen.generate_affix('suffix')
                case.affix_ipa = ipa
                case.affix_spelling = spelling
        
        return selected
    
    def _generate_pronouns(
        self,
        genders: List[NounGender],
        cases: List[NounCase]
    ) -> List[PronounEntry]:
        """Generate pronoun paradigm"""
        pronouns = []
        
        persons = ["1st", "2nd", "3rd"]
        numbers = ["singular", "plural"]
        
        # Determine if we distinguish gender in pronouns
        pronoun_genders = ["common"]
        if genders and len(genders) >= 2:
            # 3rd person might have gender
            if random.random() < 0.7:
                pronoun_genders = [g.name for g in genders]
        
        # Determine cases for pronouns
        pronoun_cases = ["nominative"]
        if cases:
            pronoun_cases = [c.name for c in cases[:min(3, len(cases))]]
        
        # Generate base forms
        base_pronouns = {}
        for person in persons:
            for number in numbers:
                genders_to_use = pronoun_genders if person == "3rd" else ["common"]
                for gender in genders_to_use:
                    key = (person, number, gender)
                    ipa, spelling = self.vocab_gen.generate_word(1, 2)
                    base_pronouns[key] = (ipa, spelling)
        
        # Create full paradigm
        for person in persons:
            for number in numbers:
                genders_to_use = pronoun_genders if person == "3rd" else ["common"]
                for gender in genders_to_use:
                    base_ipa, base_spelling = base_pronouns[(person, number, gender)]
                    
                    for case in pronoun_cases:
                        # Find case affix
                        case_obj = next((c for c in cases if c.name == case), None)
                        
                        if case_obj and case_obj.affix_ipa:
                            ipa = base_ipa + case_obj.affix_ipa
                            spelling = base_spelling + case_obj.affix_spelling
                        else:
                            ipa = base_ipa
                            spelling = base_spelling
                        
                        # English equivalent
                        english = self._get_english_pronoun(person, number, gender, case)
                        
                        pronouns.append(PronounEntry(
                            person=person,
                            number=number,
                            gender=gender,
                            case=case,
                            ipa=ipa,
                            spelling=spelling,
                            english=english
                        ))
        
        return pronouns
    
    def _get_english_pronoun(
        self,
        person: str,
        number: str,
        gender: str,
        case: str
    ) -> str:
        """Get English equivalent pronoun"""
        pronouns = {
            ("1st", "singular", "nominative"): "I",
            ("1st", "singular", "accusative"): "me",
            ("1st", "singular", "genitive"): "my/mine",
            ("1st", "singular", "dative"): "me",
            ("1st", "plural", "nominative"): "we",
            ("1st", "plural", "accusative"): "us",
            ("1st", "plural", "genitive"): "our/ours",
            ("1st", "plural", "dative"): "us",
            ("2nd", "singular", "nominative"): "you",
            ("2nd", "singular", "accusative"): "you",
            ("2nd", "singular", "genitive"): "your/yours",
            ("2nd", "singular", "dative"): "you",
            ("2nd", "plural", "nominative"): "you (pl.)",
            ("2nd", "plural", "accusative"): "you (pl.)",
            ("2nd", "plural", "genitive"): "your (pl.)",
            ("2nd", "plural", "dative"): "you (pl.)",
            ("3rd", "singular", "nominative"): "he/she/it",
            ("3rd", "singular", "accusative"): "him/her/it",
            ("3rd", "singular", "genitive"): "his/her/its",
            ("3rd", "singular", "dative"): "him/her/it",
            ("3rd", "plural", "nominative"): "they",
            ("3rd", "plural", "accusative"): "them",
            ("3rd", "plural", "genitive"): "their/theirs",
            ("3rd", "plural", "dative"): "them",
        }
        
        # Handle gender
        if person == "3rd" and number == "singular":
            if gender == "masculine":
                return pronouns.get((person, number, case), "he").replace("he/she/it", "he").replace("him/her/it", "him").replace("his/her/its", "his")
            elif gender == "feminine":
                return pronouns.get((person, number, case), "she").replace("he/she/it", "she").replace("him/her/it", "her").replace("his/her/its", "her")
            elif gender == "neuter":
                return pronouns.get((person, number, case), "it").replace("he/she/it", "it").replace("him/her/it", "it").replace("his/her/its", "its")
        
        key = (person, number, case)
        return pronouns.get(key, f"{person} {number}")
    
    def _select_tenses(self) -> List[str]:
        """Select which tenses the language distinguishes"""
        all_tenses = ["past", "present", "future"]
        
        # Some languages don't mark tense
        if random.random() < 0.1:
            return []
        
        # Most mark at least past/non-past
        if random.random() < 0.3:
            return ["past", "non-past"]
        
        return all_tenses
    
    def _select_aspects(self) -> List[str]:
        """Select which aspects the language distinguishes"""
        all_aspects = ["perfective", "imperfective", "progressive", "habitual"]
        
        if random.random() < 0.3:
            return []  # No aspect marking
        
        num_aspects = random.randint(1, 3)
        return random.sample(all_aspects, num_aspects)
    
    def _select_moods(self) -> List[str]:
        """Select which moods the language distinguishes"""
        all_moods = ["indicative", "subjunctive", "imperative", "conditional", "optative"]
        
        # At minimum, indicative and usually imperative
        moods = ["indicative"]
        
        if random.random() < 0.8:
            moods.append("imperative")
        
        # Maybe add others
        remaining = [m for m in all_moods if m not in moods]
        num_extra = random.choices([0, 1, 2], weights=[0.4, 0.4, 0.2])[0]
        moods.extend(random.sample(remaining, min(num_extra, len(remaining))))
        
        return moods
    
    def _generate_conjugations(self, grammar: GrammarSystem) -> List[VerbConjugation]:
        """Generate verb conjugation paradigm"""
        conjugations = []
        
        persons = ["1st", "2nd", "3rd"]
        numbers = ["singular", "plural"]
        
        tenses = grammar.tenses or ["present"]
        aspects = grammar.aspects or ["simple"]
        moods = grammar.moods or ["indicative"]
        
        # Generate unique affixes for each combination
        affix_cache = {}
        
        for tense in tenses:
            for aspect in aspects:
                for mood in moods:
                    # Skip unlikely combinations
                    if mood == "imperative" and tense != "present":
                        continue
                    
                    for person in persons:
                        for number in numbers:
                            key = (tense, aspect, mood, person, number)
                            
                            if key not in affix_cache:
                                ipa, spelling = self.vocab_gen.generate_affix('suffix')
                                affix_cache[key] = (ipa, spelling)
                            
                            ipa, spelling = affix_cache[key]
                            
                            conjugations.append(VerbConjugation(
                                tense=tense,
                                aspect=aspect,
                                mood=mood,
                                person=person,
                                number=number,
                                affix_ipa=ipa,
                                affix_spelling=spelling
                            ))
        
        return conjugations
    
    def describe_word_order(self, grammar: GrammarSystem) -> str:
        """Generate human-readable description of word order"""
        descriptions = {
            WordOrder.SVO: "Subject-Verb-Object (like English: 'The cat ate the mouse')",
            WordOrder.SOV: "Subject-Object-Verb (like Japanese: 'The cat the mouse ate')",
            WordOrder.VSO: "Verb-Subject-Object (like Welsh: 'Ate the cat the mouse')",
            WordOrder.VOS: "Verb-Object-Subject (like Malagasy: 'Ate the mouse the cat')",
            WordOrder.OVS: "Object-Verb-Subject ('The mouse ate the cat')",
            WordOrder.OSV: "Object-Subject-Verb ('The mouse the cat ate')",
        }
        return descriptions.get(grammar.word_order, str(grammar.word_order))
