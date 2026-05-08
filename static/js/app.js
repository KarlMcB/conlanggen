/**
 * ConlangGen Web - Frontend JavaScript
 */

// State management
const state = {
    currentLanguageId: null,
    allWords: [],
    ipaChart: null,
    selectedConsonants: new Set(),
    selectedVowels: new Set()
};

// DOM Elements
const elements = {
    // Form elements
    languageName: document.getElementById('language-name'),
    seed: document.getElementById('seed'),
    numWords: document.getElementById('num-words'),
    frequency: document.getElementById('frequency'),
    presetSelect: document.getElementById('preset-select'),
    presetInfo: document.getElementById('preset-info'),
    presetConsonants: document.getElementById('preset-consonants'),
    presetVowels: document.getElementById('preset-vowels'),
    numConsonants: document.getElementById('num-consonants'),
    numVowels: document.getElementById('num-vowels'),
    includeDiphthongs: document.getElementById('include-diphthongs'),
    includeLongVowels: document.getElementById('include-long-vowels'),
    includeTones: document.getElementById('include-tones'),
    consonantPicker: document.getElementById('consonant-picker'),
    vowelPicker: document.getElementById('vowel-picker'),
    generateBtn: document.getElementById('generate-btn'),
    
    // Results elements
    results: document.getElementById('results'),
    resultName: document.getElementById('result-name'),
    resultConsonants: document.getElementById('result-consonants'),
    resultVowels: document.getElementById('result-vowels'),
    resultDiphthongs: document.getElementById('result-diphthongs'),
    resultDiphthongsContainer: document.getElementById('result-diphthongs-container'),
    resultWordOrder: document.getElementById('result-word-order'),
    resultAdjOrder: document.getElementById('result-adj-order'),
    resultGenders: document.getElementById('result-genders'),
    resultCases: document.getElementById('result-cases'),
    resultTenses: document.getElementById('result-tenses'),
    resultPlural: document.getElementById('result-plural'),
    affixesTable: document.getElementById('affixes-table').querySelector('tbody'),
    wordsTable: document.getElementById('words-table').querySelector('tbody'),
    loadMoreWords: document.getElementById('load-more-words'),
    wordSearch: document.getElementById('word-search'),
    posFilter: document.getElementById('pos-filter'),
    
    // Export buttons
    exportJson: document.getElementById('export-json'),
    exportHtml: document.getElementById('export-html'),
    
    // Translator
    translateInput: document.getElementById('translate-input'),
    translatePos: document.getElementById('translate-pos'),
    translateBtn: document.getElementById('translate-btn'),
    translationResult: document.getElementById('translation-result')
};

// Initialize the application
document.addEventListener('DOMContentLoaded', () => {
    initTabs();
    initPresetSelect();
    loadIpaChart();
    initEventListeners();
    initIPAKeyboardModal();
});

/**
 * Initialize tab switching
 */
function initTabs() {
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');
    
    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const tabId = btn.dataset.tab;
            
            tabBtns.forEach(b => b.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));
            
            btn.classList.add('active');
            document.getElementById(`tab-${tabId}`).classList.add('active');
        });
    });
}

/**
 * Initialize preset selection
 */
function initPresetSelect() {
    elements.presetSelect.addEventListener('change', async () => {
        const preset = elements.presetSelect.value;
        
        if (!preset) {
            elements.presetInfo.classList.add('hidden');
            return;
        }
        
        try {
            const response = await fetch('/api/presets');
            const presets = await response.json();
            
            if (presets[preset]) {
                const data = presets[preset];
                elements.presetConsonants.textContent = data.consonants.join(' ');
                elements.presetVowels.textContent = data.vowels.join(' ');
                elements.presetInfo.classList.remove('hidden');
            }
        } catch (error) {
            console.error('Error loading preset:', error);
        }
    });
}

/**
 * Load IPA chart for custom phoneme selection
 */
async function loadIpaChart() {
    try {
        const response = await fetch('/api/ipa-chart');
        state.ipaChart = await response.json();
        
        // Populate consonant picker
        const commonConsonants = ['p', 'b', 't', 'd', 'k', 'g', 'm', 'n', 'ŋ', 'f', 'v', 's', 'z', 
                                   'ʃ', 'ʒ', 'h', 'r', 'l', 'j', 'w', 'θ', 'ð', 'tʃ', 'dʒ'];
        
        commonConsonants.forEach(c => {
            if (state.ipaChart.consonants[c]) {
                const btn = createPhonemeButton(c, 'consonant');
                elements.consonantPicker.appendChild(btn);
            }
        });
        
        // Populate vowel picker
        const commonVowels = ['a', 'e', 'i', 'o', 'u', 'ə', 'ɪ', 'ʊ', 'ɛ', 'ɔ', 'æ', 'ɑ', 'ʌ'];
        
        commonVowels.forEach(v => {
            if (state.ipaChart.vowels[v]) {
                const btn = createPhonemeButton(v, 'vowel');
                elements.vowelPicker.appendChild(btn);
            }
        });
        
    } catch (error) {
        console.error('Error loading IPA chart:', error);
    }
}

/**
 * Create a phoneme selection button
 */
function createPhonemeButton(phoneme, type) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'phoneme-btn';
    btn.textContent = phoneme;
    btn.title = type === 'consonant' 
        ? state.ipaChart.consonants[phoneme]?.description 
        : state.ipaChart.vowels[phoneme]?.description;
    
    btn.addEventListener('click', () => {
        btn.classList.toggle('selected');
        
        if (type === 'consonant') {
            if (btn.classList.contains('selected')) {
                state.selectedConsonants.add(phoneme);
            } else {
                state.selectedConsonants.delete(phoneme);
            }
        } else {
            if (btn.classList.contains('selected')) {
                state.selectedVowels.add(phoneme);
            } else {
                state.selectedVowels.delete(phoneme);
            }
        }
    });
    
    return btn;
}

/**
 * Initialize event listeners
 */
function initEventListeners() {
    // Generate button
    elements.generateBtn.addEventListener('click', generateLanguage);
    
    // Export buttons
    elements.exportJson.addEventListener('click', () => exportLanguage('json'));
    elements.exportHtml.addEventListener('click', () => exportLanguage('html'));
    
    // Load more words
    elements.loadMoreWords.addEventListener('click', loadAllWords);
    
    // Word search and filter
    elements.wordSearch.addEventListener('input', filterWords);
    elements.posFilter.addEventListener('change', filterWords);
    
    // Translator
    elements.translateBtn.addEventListener('click', translateWord);
    elements.translateInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') translateWord();
    });
}

/**
 * Generate a new language
 */
async function generateLanguage() {
    const name = elements.languageName.value.trim() || 'Unnamed Language';
    
    // Determine which tab is active
    const activeTab = document.querySelector('.tab-btn.active').dataset.tab;
    
    const data = {
        name: name,
        seed: elements.seed.value || null,
        num_words: parseInt(elements.numWords.value) || 200,
        frequency: elements.frequency.value
    };
    
    if (activeTab === 'preset') {
        data.preset = elements.presetSelect.value;
    } else if (activeTab === 'custom') {
        data.consonants = Array.from(state.selectedConsonants);
        data.vowels = Array.from(state.selectedVowels);
        
        if (data.consonants.length === 0 || data.vowels.length === 0) {
            alert('Please select at least one consonant and one vowel');
            return;
        }
    } else {
        data.num_consonants = parseInt(elements.numConsonants.value) || 20;
        data.num_vowels = parseInt(elements.numVowels.value) || 7;
        data.include_diphthongs = elements.includeDiphthongs.checked;
        data.include_long_vowels = elements.includeLongVowels.checked;
        data.include_tones = elements.includeTones.checked;
    }
    
    // Show loading state
    elements.generateBtn.disabled = true;
    elements.generateBtn.textContent = '⏳ Generating...';
    
    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (result.success) {
            state.currentLanguageId = result.language_id;
            state.allWords = result.vocabulary.sample_words;
            displayResults(result);
        } else {
            alert('Error: ' + result.error);
        }
    } catch (error) {
        console.error('Error generating language:', error);
        alert('Error generating language. Please try again.');
    } finally {
        elements.generateBtn.disabled = false;
        elements.generateBtn.textContent = '✨ Generate Language';
    }
}

/**
 * Display generation results
 */
function displayResults(result) {
    elements.results.classList.remove('hidden');
    elements.resultName.textContent = result.name;
    
    // Phonology
    elements.resultConsonants.innerHTML = result.phonology.consonants
        .map(c => `<span class="phoneme-tag">${c}</span>`).join('');
    
    elements.resultVowels.innerHTML = result.phonology.vowels
        .map(v => `<span class="phoneme-tag">${v}</span>`).join('');
    
    if (result.phonology.diphthongs && result.phonology.diphthongs.length > 0) {
        elements.resultDiphthongsContainer.classList.remove('hidden');
        elements.resultDiphthongs.innerHTML = result.phonology.diphthongs
            .map(d => `<span class="phoneme-tag">${d}</span>`).join('');
    } else {
        elements.resultDiphthongsContainer.classList.add('hidden');
    }
    
    // Grammar
    elements.resultWordOrder.textContent = result.grammar.word_order;
    elements.resultAdjOrder.textContent = result.grammar.adjective_order + ' the noun';
    
    if (result.grammar.genders && result.grammar.genders.length > 0) {
        elements.resultGenders.textContent = result.grammar.genders
            .map(g => g.name).join(', ');
    } else {
        elements.resultGenders.textContent = 'None';
    }
    
    if (result.grammar.cases && result.grammar.cases.length > 0) {
        elements.resultCases.textContent = result.grammar.cases
            .map(c => c.name).join(', ');
    } else {
        elements.resultCases.textContent = 'None';
    }
    
    elements.resultTenses.textContent = result.grammar.tenses.join(', ') || 'None';
    elements.resultPlural.textContent = '-' + result.grammar.plural_suffix || 'None';
    
    // Affixes
    elements.affixesTable.innerHTML = '';
    result.affixes.forEach(affix => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${affix.function}</td>
            <td>${affix.type}</td>
            <td class="spelling">${affix.type === 'suffix' ? '-' : ''}${affix.spelling}</td>
            <td class="ipa">/${affix.ipa}/</td>
        `;
        elements.affixesTable.appendChild(row);
    });
    
    // Words
    displayWords(result.vocabulary.sample_words);
    elements.loadMoreWords.classList.remove('hidden');
    
    // Scroll to results
    elements.results.scrollIntoView({ behavior: 'smooth' });
}

/**
 * Display words in the table
 */
function displayWords(words) {
    elements.wordsTable.innerHTML = '';
    
    words.forEach(word => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${word.english}</td>
            <td class="spelling">${word.spelling}</td>
            <td class="ipa">/${word.ipa}/</td>
            <td>${word.pos}</td>
        `;
        elements.wordsTable.appendChild(row);
    });
}

/**
 * Load all words for the current language
 */
async function loadAllWords() {
    if (!state.currentLanguageId) return;
    
    try {
        const response = await fetch(`/api/language/${state.currentLanguageId}/words`);
        const result = await response.json();
        
        state.allWords = result.words;
        displayWords(result.words);
        elements.loadMoreWords.classList.add('hidden');
    } catch (error) {
        console.error('Error loading words:', error);
    }
}

/**
 * Filter words based on search and POS
 */
function filterWords() {
    const searchTerm = elements.wordSearch.value.toLowerCase();
    const posFilter = elements.posFilter.value;
    
    const filtered = state.allWords.filter(word => {
        const matchesSearch = word.english.toLowerCase().includes(searchTerm) ||
                              word.spelling.toLowerCase().includes(searchTerm);
        const matchesPos = !posFilter || word.pos === posFilter;
        return matchesSearch && matchesPos;
    });
    
    displayWords(filtered);
}

/**
 * Export language in specified format
 */
function exportLanguage(format) {
    if (!state.currentLanguageId) return;
    
    window.location.href = `/api/language/${state.currentLanguageId}/export/${format}`;
}

/**
 * IPA Keyboard modal
 */
function initIPAKeyboardModal() {
    const dialog = document.getElementById('ipa-kb-dialog');
    const iframe = document.getElementById('ipa-kb-iframe');
    let pendingMode = null;
    let iframeReady = false;

    // Open keyboard when either "IPA Keyboard" button is clicked
    document.querySelectorAll('.btn-open-kb').forEach(btn => {
        btn.addEventListener('click', () => {
            pendingMode = btn.dataset.mode;
            const initial = pendingMode === 'consonant'
                ? [...state.selectedConsonants]
                : [...state.selectedVowels];

            if (iframeReady) {
                iframe.contentWindow.postMessage({ type: 'ipa-init', mode: pendingMode, initial }, '*');
            }
            dialog.showModal();
        });
    });

    // Close on backdrop click
    dialog.addEventListener('click', e => {
        if (e.target === dialog) dialog.close();
    });

    // Messages from the iframe
    window.addEventListener('message', e => {
        if (e.data.type === 'ipa-ready') {
            iframeReady = true;
            // If the dialog is already open, send init now
            if (dialog.open && pendingMode) {
                const initial = pendingMode === 'consonant'
                    ? [...state.selectedConsonants]
                    : [...state.selectedVowels];
                iframe.contentWindow.postMessage({ type: 'ipa-init', mode: pendingMode, initial }, '*');
            }
        }

        if (e.data.type === 'ipa-confirm') {
            const phonemes = e.data.phonemes || [];
            if (e.data.mode === 'consonant') {
                state.selectedConsonants = new Set(phonemes);
                syncPickerButtons(elements.consonantPicker, state.selectedConsonants);
            } else {
                state.selectedVowels = new Set(phonemes);
                syncPickerButtons(elements.vowelPicker, state.selectedVowels);
            }
            dialog.close();
        }

        if (e.data.type === 'ipa-cancel') {
            dialog.close();
        }
    });
}

/**
 * Sync the quick-pick buttons to match the keyboard selection.
 * Buttons already in the picker get toggled; new phonemes (not in the
 * picker list) are added as new buttons.
 */
function syncPickerButtons(pickerEl, selectionSet) {
    // Update existing buttons
    pickerEl.querySelectorAll('.phoneme-btn').forEach(btn => {
        btn.classList.toggle('selected', selectionSet.has(btn.textContent));
    });

    // Add buttons for phonemes the quick-picker doesn't already show
    const existing = new Set(
        [...pickerEl.querySelectorAll('.phoneme-btn')].map(b => b.textContent)
    );
    selectionSet.forEach(sym => {
        if (!existing.has(sym)) {
            const type = pickerEl.id === 'consonant-picker' ? 'consonant' : 'vowel';
            const btn = createPhonemeButton(sym, type);
            btn.classList.add('selected');
            pickerEl.appendChild(btn);
        }
    });
}

/**
 * Translate an English word
 */
async function translateWord() {
    const word = elements.translateInput.value.trim();
    const pos = elements.translatePos.value;
    
    if (!word) return;
    if (!state.currentLanguageId) {
        alert('Please generate a language first');
        return;
    }
    
    try {
        const response = await fetch('/api/translate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                language_id: state.currentLanguageId,
                word: word,
                pos: pos
            })
        });
        
        const result = await response.json();
        
        elements.translationResult.classList.remove('hidden');
        elements.translationResult.innerHTML = `
            <div>
                <strong>${result.english}</strong> (${result.pos}) →
                <span class="word">${result.spelling}</span>
                <span class="ipa">/${result.ipa}/</span>
                ${result.is_new ? '<em>(newly generated)</em>' : ''}
            </div>
        `;
        
        // Add to words list if new
        if (result.is_new) {
            state.allWords.push(result);
        }
        
    } catch (error) {
        console.error('Error translating word:', error);
    }
}
