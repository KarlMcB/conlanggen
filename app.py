#!/usr/bin/env python3
"""
ConlangGen Web - Flask Application
A web-based constructed language generator
"""

from flask import Flask, render_template, request, jsonify, send_file, session
import json
import os
import tempfile
from datetime import datetime

# Import conlang generator modules
from phonology import PhonologyGenerator, PhonologySystem, FrequencyDropoff
from vocabulary import VocabularyGenerator, DictionaryBuilder
from grammar import GrammarGenerator
from word_list import get_all_words_with_pos
from config import LanguageConfig
from ipa_data import LANGUAGE_PRESETS, ALL_CONSONANTS, VOWELS, DIPHTHONGS

app = Flask(__name__)
app.secret_key = os.urandom(24)  # For session management

# Store generated languages in memory (in production, use a database)
languages_cache = {}


@app.route('/')
def index():
    """Main page with language generator interface"""
    return render_template('index.html', presets=LANGUAGE_PRESETS)


@app.route('/ipa-keyboard')
def ipa_keyboard():
    """Standalone IPA phoneme picker (embedded as iframe)"""
    return render_template('ipa_keyboard.html')


@app.route('/api/presets')
def get_presets():
    """Get list of available language presets"""
    presets = {}
    for name, data in LANGUAGE_PRESETS.items():
        presets[name] = {
            'description': data.get('description', ''),
            'consonants': data.get('consonants', []),
            'vowels': data.get('vowels', []),
            'num_consonants': len(data.get('consonants', [])),
            'num_vowels': len(data.get('vowels', []))
        }
    return jsonify(presets)


@app.route('/api/ipa-chart')
def get_ipa_chart():
    """Get full IPA phoneme inventory for interactive selection"""
    return jsonify({
        'consonants': {k: v for k, v in ALL_CONSONANTS.items()},
        'vowels': {k: v for k, v in VOWELS.items()},
        'diphthongs': {k: v for k, v in DIPHTHONGS.items()}
    })


@app.route('/api/generate', methods=['POST'])
def generate_language():
    """Generate a new language based on provided parameters"""
    try:
        data = request.get_json()
        
        # Extract parameters
        name = data.get('name', 'Unnamed Language')
        seed = data.get('seed')
        if seed:
            seed = int(seed)
        
        preset = data.get('preset')
        custom_consonants = data.get('consonants', [])
        custom_vowels = data.get('vowels', [])
        
        num_consonants = int(data.get('num_consonants', 20))
        num_vowels = int(data.get('num_vowels', 7))
        num_words = int(data.get('num_words', 200))
        
        include_diphthongs = data.get('include_diphthongs', True)
        include_long_vowels = data.get('include_long_vowels', False)
        include_tones = data.get('include_tones', False)
        
        frequency = data.get('frequency', 'medium')
        freq_map = {
            'fast': FrequencyDropoff.FAST,
            'medium': FrequencyDropoff.MEDIUM,
            'equiprobable': FrequencyDropoff.EQUIPROBABLE
        }
        
        # Generate phonology
        phon_gen = PhonologyGenerator(seed=seed)
        
        if preset and preset in LANGUAGE_PRESETS:
            phonology = phon_gen.from_preset(preset)
        elif custom_consonants and custom_vowels:
            phonology = phon_gen.from_custom(custom_consonants, custom_vowels)
        else:
            phonology = phon_gen.generate_random_phonology(
                num_consonants=num_consonants,
                num_vowels=num_vowels,
                include_diphthongs=include_diphthongs,
                include_long_vowels=include_long_vowels,
                include_tones=include_tones,
                frequency_dropoff=freq_map.get(frequency, FrequencyDropoff.MEDIUM)
            )
        
        # Generate vocabulary
        dictionary = DictionaryBuilder(phonology, seed=seed)
        all_words = get_all_words_with_pos()
        words_to_generate = all_words[:min(num_words, len(all_words))]
        dictionary.add_words_from_list(words_to_generate)
        
        # Generate grammar
        vocab_gen = VocabularyGenerator(phonology, seed=seed)
        gram_gen = GrammarGenerator(vocab_gen, seed=seed)
        grammar = gram_gen.generate_random_grammar()
        
        # Generate affixes
        for affix_type in ['DOER', 'ACT.OF', 'QUALITY.OF.BEING', 'ADVERB']:
            dictionary.generate_affix(affix_type, 'suffix')
        
        # Create unique ID for this language
        lang_id = f"{name.lower().replace(' ', '_')}_{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        # Store in cache
        languages_cache[lang_id] = {
            'name': name,
            'phonology': phonology,
            'grammar': grammar,
            'dictionary': dictionary,
            'seed': seed
        }
        
        # Prepare response
        response = {
            'success': True,
            'language_id': lang_id,
            'name': name,
            'phonology': {
                'consonants': phonology.consonants,
                'vowels': phonology.vowels,
                'diphthongs': phonology.diphthongs,
                'stress_pattern': phonology.stress_pattern
            },
            'grammar': {
                'word_order': grammar.word_order.value,
                'adjective_order': grammar.adjective_order.value,
                'possessive_order': grammar.possessive_order.value,
                'adposition_type': grammar.adposition_type.value,
                'num_genders': len(grammar.genders),
                'genders': [{'name': g.name, 'abbr': g.abbreviation} for g in grammar.genders],
                'num_cases': len(grammar.cases),
                'cases': [{'name': c.name, 'abbr': c.abbreviation, 'function': c.function} for c in grammar.cases],
                'tenses': grammar.tenses,
                'plural_suffix': grammar.plural_affix_spelling
            },
            'vocabulary': {
                'total_words': len(dictionary.dictionary),
                'sample_words': [
                    {
                        'english': w.english,
                        'spelling': w.spelling,
                        'ipa': w.ipa,
                        'pos': w.part_of_speech
                    }
                    for w in list(dictionary.dictionary.values())[:50]
                ]
            },
            'affixes': [
                {'function': a.function, 'spelling': a.spelling, 'ipa': a.ipa, 'type': a.affix_type}
                for a in dictionary.affixes.values()
            ]
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/language/<lang_id>/words')
def get_language_words(lang_id):
    """Get all words for a language"""
    if lang_id not in languages_cache:
        return jsonify({'error': 'Language not found'}), 404
    
    lang = languages_cache[lang_id]
    dictionary = lang['dictionary']
    
    words = [
        {
            'english': w.english,
            'spelling': w.spelling,
            'ipa': w.ipa,
            'pos': w.part_of_speech
        }
        for w in dictionary.get_all_words()
    ]
    
    return jsonify({'words': words, 'total': len(words)})


@app.route('/api/language/<lang_id>/export/json')
def export_json(lang_id):
    """Export language as JSON file"""
    if lang_id not in languages_cache:
        return jsonify({'error': 'Language not found'}), 404
    
    lang = languages_cache[lang_id]
    
    # Create temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        LanguageConfig.save_language(
            f.name,
            language_name=lang['name'],
            phonology=lang['phonology'],
            grammar=lang['grammar'],
            dictionary=lang['dictionary'],
            seed=lang['seed']
        )
        temp_path = f.name
    
    return send_file(
        temp_path,
        mimetype='application/json',
        as_attachment=True,
        download_name=f"{lang['name'].lower().replace(' ', '_')}.conlang.json"
    )


@app.route('/api/language/<lang_id>/export/html')
def export_html(lang_id):
    """Export language as HTML document"""
    if lang_id not in languages_cache:
        return jsonify({'error': 'Language not found'}), 404
    
    lang = languages_cache[lang_id]
    
    # Generate HTML document
    html = render_template(
        'export.html',
        name=lang['name'],
        phonology=lang['phonology'],
        grammar=lang['grammar'],
        dictionary=lang['dictionary']
    )
    
    # Create temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False, encoding='utf-8') as f:
        f.write(html)
        temp_path = f.name
    
    return send_file(
        temp_path,
        mimetype='text/html',
        as_attachment=True,
        download_name=f"{lang['name'].lower().replace(' ', '_')}.html"
    )


@app.route('/api/translate', methods=['POST'])
def translate_word():
    """Generate a conlang word for a given English word"""
    data = request.get_json()
    lang_id = data.get('language_id')
    english_word = data.get('word', '').strip().lower()
    pos = data.get('pos', 'noun')
    
    if lang_id not in languages_cache:
        return jsonify({'error': 'Language not found'}), 404
    
    lang = languages_cache[lang_id]
    dictionary = lang['dictionary']
    
    # Check if word already exists
    existing = dictionary.get_word(english_word)
    if existing:
        return jsonify({
            'english': existing.english,
            'spelling': existing.spelling,
            'ipa': existing.ipa,
            'pos': existing.part_of_speech,
            'is_new': False
        })
    
    # Generate new word
    new_word = dictionary.add_word(english_word, pos)
    
    return jsonify({
        'english': new_word.english,
        'spelling': new_word.spelling,
        'ipa': new_word.ipa,
        'pos': new_word.part_of_speech,
        'is_new': True
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
