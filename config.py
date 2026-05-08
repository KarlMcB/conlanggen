"""
Configuration Module - Save/load language configurations
"""

import json
import os
from typing import Dict, Any, Optional
from dataclasses import asdict
from datetime import datetime

from phonology import PhonologySystem, SyllableStructure, SoundChange, FrequencyDropoff
from grammar import (
    GrammarSystem, WordOrder, AdjectiveOrder, PossessiveOrder, 
    AdpositionType, NounGender, NounCase, PronounEntry, VerbConjugation
)
from vocabulary import DictionaryBuilder


class LanguageConfig:
    """Manages language configuration save/load"""
    
    @staticmethod
    def save_language(
        filepath: str,
        language_name: str,
        phonology: PhonologySystem,
        grammar: GrammarSystem,
        dictionary: DictionaryBuilder,
        seed: Optional[int] = None,
        custom_spelling: Optional[Dict[str, str]] = None,
        metadata: Optional[Dict] = None
    ) -> str:
        """Save complete language configuration to JSON file"""
        
        config = {
            'version': '1.0',
            'created': datetime.now().isoformat(),
            'language_name': language_name,
            'seed': seed,
            
            'phonology': LanguageConfig._serialize_phonology(phonology),
            'grammar': LanguageConfig._serialize_grammar(grammar),
            'dictionary': dictionary.export_dictionary(),
            'custom_spelling': custom_spelling or {},
            'metadata': metadata or {},
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        
        return filepath
    
    @staticmethod
    def load_language(filepath: str) -> Dict[str, Any]:
        """Load language configuration from JSON file"""
        
        with open(filepath, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        # Reconstruct objects
        phonology = LanguageConfig._deserialize_phonology(config['phonology'])
        grammar = LanguageConfig._deserialize_grammar(config['grammar'])
        
        return {
            'language_name': config.get('language_name', 'Unnamed'),
            'seed': config.get('seed'),
            'phonology': phonology,
            'grammar': grammar,
            'dictionary_data': config.get('dictionary', {}),
            'custom_spelling': config.get('custom_spelling', {}),
            'metadata': config.get('metadata', {}),
            'version': config.get('version', '1.0'),
            'created': config.get('created'),
        }
    
    @staticmethod
    def _serialize_phonology(phonology: PhonologySystem) -> Dict:
        """Serialize PhonologySystem to dict"""
        struct = phonology.syllable_structure
        
        return {
            'consonants': phonology.consonants,
            'vowels': phonology.vowels,
            'diphthongs': phonology.diphthongs,
            'syllable_structure': {
                'word_initial_consonants': struct.word_initial_consonants,
                'word_initial_clusters': struct.word_initial_clusters,
                'mid_word_consonants': struct.mid_word_consonants,
                'mid_word_clusters': struct.mid_word_clusters,
                'word_final_consonants': struct.word_final_consonants,
                'word_final_clusters': struct.word_final_clusters,
                'max_onset_length': struct.max_onset_length,
                'max_coda_length': struct.max_coda_length,
                'vowel_initial_allowed': struct.vowel_initial_allowed,
                'vowel_final_allowed': struct.vowel_final_allowed,
                'vowel_initial_probability': struct.vowel_initial_probability,
                'vowel_final_probability': struct.vowel_final_probability,
            },
            'illegal_combinations': list(phonology.illegal_combinations),
            'sound_changes': [
                {'target': sc.target, 'replacement': sc.replacement, 'environment': sc.environment}
                for sc in phonology.sound_changes
            ],
            'frequency_dropoff': phonology.frequency_dropoff.value,
            'tones': phonology.tones,
            'tone_representation': phonology.tone_representation,
            'stress_pattern': phonology.stress_pattern,
        }
    
    @staticmethod
    def _deserialize_phonology(data: Dict) -> PhonologySystem:
        """Deserialize dict to PhonologySystem"""
        struct_data = data.get('syllable_structure', {})
        
        syllable_structure = SyllableStructure(
            word_initial_consonants=struct_data.get('word_initial_consonants', []),
            word_initial_clusters=struct_data.get('word_initial_clusters', []),
            mid_word_consonants=struct_data.get('mid_word_consonants', []),
            mid_word_clusters=struct_data.get('mid_word_clusters', []),
            word_final_consonants=struct_data.get('word_final_consonants', []),
            word_final_clusters=struct_data.get('word_final_clusters', []),
            max_onset_length=struct_data.get('max_onset_length', 2),
            max_coda_length=struct_data.get('max_coda_length', 2),
            vowel_initial_allowed=struct_data.get('vowel_initial_allowed', True),
            vowel_final_allowed=struct_data.get('vowel_final_allowed', True),
            vowel_initial_probability=struct_data.get('vowel_initial_probability', 0.2),
            vowel_final_probability=struct_data.get('vowel_final_probability', 0.5),
        )
        
        sound_changes = [
            SoundChange(
                target=sc['target'],
                replacement=sc['replacement'],
                environment=sc.get('environment', '')
            )
            for sc in data.get('sound_changes', [])
        ]
        
        dropoff_value = data.get('frequency_dropoff', 'medium')
        frequency_dropoff = FrequencyDropoff(dropoff_value)
        
        return PhonologySystem(
            consonants=data.get('consonants', []),
            vowels=data.get('vowels', []),
            diphthongs=data.get('diphthongs', []),
            syllable_structure=syllable_structure,
            illegal_combinations=set(data.get('illegal_combinations', [])),
            sound_changes=sound_changes,
            frequency_dropoff=frequency_dropoff,
            tones=data.get('tones', []),
            tone_representation=data.get('tone_representation', 'diacritics'),
            stress_pattern=data.get('stress_pattern', 'penultimate'),
        )
    
    @staticmethod
    def _serialize_grammar(grammar: GrammarSystem) -> Dict:
        """Serialize GrammarSystem to dict"""
        return {
            'word_order': grammar.word_order.value,
            'adjective_order': grammar.adjective_order.value,
            'determiner_order': grammar.determiner_order.value,
            'possessive_order': grammar.possessive_order.value,
            'adposition_type': grammar.adposition_type.value,
            
            'genders': [
                {'name': g.name, 'abbreviation': g.abbreviation, 'description': g.description}
                for g in grammar.genders
            ],
            'cases': [
                {
                    'name': c.name, 'abbreviation': c.abbreviation, 
                    'function': c.function, 'affix_ipa': c.affix_ipa, 
                    'affix_spelling': c.affix_spelling
                }
                for c in grammar.cases
            ],
            
            'has_articles': grammar.has_articles,
            'has_plural': grammar.has_plural,
            'plural_affix_ipa': grammar.plural_affix_ipa,
            'plural_affix_spelling': grammar.plural_affix_spelling,
            
            'pronouns': [
                {
                    'person': p.person, 'number': p.number, 'gender': p.gender,
                    'case': p.case, 'ipa': p.ipa, 'spelling': p.spelling, 'english': p.english
                }
                for p in grammar.pronouns
            ],
            
            'tenses': grammar.tenses,
            'aspects': grammar.aspects,
            'moods': grammar.moods,
            
            'verb_conjugations': [
                {
                    'tense': vc.tense, 'aspect': vc.aspect, 'mood': vc.mood,
                    'person': vc.person, 'number': vc.number,
                    'affix_ipa': vc.affix_ipa, 'affix_spelling': vc.affix_spelling,
                    'affix_type': vc.affix_type
                }
                for vc in grammar.verb_conjugations
            ],
        }
    
    @staticmethod
    def _deserialize_grammar(data: Dict) -> GrammarSystem:
        """Deserialize dict to GrammarSystem"""
        
        genders = [
            NounGender(
                name=g['name'],
                abbreviation=g['abbreviation'],
                description=g.get('description', '')
            )
            for g in data.get('genders', [])
        ]
        
        cases = [
            NounCase(
                name=c['name'],
                abbreviation=c['abbreviation'],
                function=c['function'],
                affix_ipa=c.get('affix_ipa', ''),
                affix_spelling=c.get('affix_spelling', '')
            )
            for c in data.get('cases', [])
        ]
        
        pronouns = [
            PronounEntry(
                person=p['person'],
                number=p['number'],
                gender=p['gender'],
                case=p['case'],
                ipa=p['ipa'],
                spelling=p['spelling'],
                english=p['english']
            )
            for p in data.get('pronouns', [])
        ]
        
        conjugations = [
            VerbConjugation(
                tense=vc['tense'],
                aspect=vc['aspect'],
                mood=vc['mood'],
                person=vc['person'],
                number=vc['number'],
                affix_ipa=vc['affix_ipa'],
                affix_spelling=vc['affix_spelling'],
                affix_type=vc.get('affix_type', 'suffix')
            )
            for vc in data.get('verb_conjugations', [])
        ]
        
        return GrammarSystem(
            word_order=WordOrder(data.get('word_order', 'SVO')),
            adjective_order=AdjectiveOrder(data.get('adjective_order', 'before')),
            determiner_order=AdjectiveOrder(data.get('determiner_order', 'before')),
            possessive_order=PossessiveOrder(data.get('possessive_order', 'possessor-possessed')),
            adposition_type=AdpositionType(data.get('adposition_type', 'preposition')),
            
            genders=genders,
            cases=cases,
            
            has_articles=data.get('has_articles', True),
            has_plural=data.get('has_plural', True),
            plural_affix_ipa=data.get('plural_affix_ipa', ''),
            plural_affix_spelling=data.get('plural_affix_spelling', ''),
            
            pronouns=pronouns,
            
            tenses=data.get('tenses', []),
            aspects=data.get('aspects', []),
            moods=data.get('moods', []),
            
            verb_conjugations=conjugations,
        )


def list_saved_languages(directory: str = ".") -> list:
    """List all saved language files in a directory"""
    languages = []
    
    for filename in os.listdir(directory):
        if filename.endswith('.conlang.json'):
            filepath = os.path.join(directory, filename)
            try:
                with open(filepath, 'r') as f:
                    data = json.load(f)
                    languages.append({
                        'filename': filename,
                        'name': data.get('language_name', 'Unknown'),
                        'created': data.get('created', 'Unknown'),
                    })
            except (json.JSONDecodeError, IOError):
                continue
    
    return languages
