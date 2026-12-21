"""Set language on the new Greek article without changing older pages.

The article override also survives Material's instant navigation, which can retain
the previous page's root element. This hook makes no network requests.
"""
import re


def on_post_page(output, *, page, config):
    if page.file.src_uri != 'el/fthorio-enanti-ydroxyapatiti-odontokrema.md':
        return output
    output, roots = re.subn(r'''(<html\b[^>]*\blang=)(?:"[^"]*"|'[^']*'|[^\s>]+)''', r'\1"el"', output, count=1)
    output, articles = re.subn(r'<article(?=\s)', '<article lang="el"', output, count=1)
    assert roots == articles == 1, ('Greek page language anchors changed', roots, articles, re.findall(r'<(?:html|article)\b[^>]*>', output)[:2])
    return output
