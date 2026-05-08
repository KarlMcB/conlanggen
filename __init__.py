"""
ConlangGen - A Constructed Language Generator

A modular Python package for generating constructed languages (conlangs)
for fantasy writing and world-building.

Based on the Vulgarlang model.
"""

__version__ = "1.0.0"
__author__ = "ConlangGen"

from .phonology import PhonologyGenerator, PhonologySystem, FrequencyDropoff
from .vocabulary import VocabularyGenerator, DictionaryBuilder, ConlangWord
from .grammar import GrammarGenerator, GrammarSystem, WordOrder
from .latex_output import LaTeXGenerator
from .config import LanguageConfig

__all__ = [
    'PhonologyGenerator',
    'PhonologySystem', 
    'FrequencyDropoff',
    'VocabularyGenerator',
    'DictionaryBuilder',
    'ConlangWord',
    'GrammarGenerator',
    'GrammarSystem',
    'WordOrder',
    'LaTeXGenerator',
    'LanguageConfig',
]
