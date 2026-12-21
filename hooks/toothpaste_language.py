"""Set language on the new Greek article without changing older pages.

The article override also survives Material's instant navigation, which can retain
the previous page's root element. This hook makes no network requests.
"""
import re


def on_post_page(output, *, page, config):
    languages = {
        'fluoride-vs-hydroxyapatite-toothpaste.md': 'en',
        'el/fthorio-enanti-ydroxyapatiti-odontokrema.md': 'el',
    }
    language = languages.get(page.file.src_uri)
    if not language:
        return output
    output, roots = re.subn(r'''(<html\b[^>]*\blang=)(?:"[^"]*"|'[^']*'|[^\s>]+)''', lambda m: m.group(1)+'"'+language+'"', output, count=1)
    output, articles = re.subn(r'<article(?=\s)', '<article lang="'+language+'"', output, count=1)
    # Material's instant loader re-creates inline scripts without their type.
    # Inert templates keep JSON as data while the shared quiz reader supports both.
    output, banks = re.subn(r'<script\b(?=[^>]*\bclass=["\']?rlw-quiz-data)[^>]*>(.*?)</script>',
                            r'<template class="rlw-quiz-data">\1</template>', output, count=1, flags=re.S)
    assert roots == articles == 1, ('Greek page language anchors changed', roots, articles, re.findall(r'<(?:html|article)\b[^>]*>', output)[:2])
    assert banks == 1, 'Quiz bank anchor changed'
    return output
