#!/usr/bin/env python3
"""Structural verifier for chapter summary pages.
Usage: python3 scripts/verify_chapter.py chapters/capN.html
"""
import re, sys
from html.parser import HTMLParser

class TagBalanceChecker(HTMLParser):
    VOID = {"meta","link","br","hr","img","input","source","wbr"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors = [], []
    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID: self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in self.VOID: return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"unbalanced </{tag}> near line {self.getpos()[0]}")
        else:
            self.stack.pop()

def main(path):
    html = open(path, encoding="utf-8").read()
    errs = []
    checker = TagBalanceChecker(); checker.feed(html)
    if checker.stack: errs.append(f"unclosed tags: {checker.stack}")
    errs += checker.errors[:5]
    def count(pattern): return len(re.findall(pattern, html))
    checks = [
        (count(r'class="[^"]*content-section') >= 4, "needs >=4 content sections"),
        (count(r'class="source-ref"') >= 4, "needs >=4 source-ref citations"),
        (5 <= count(r'data-quiz|data-reveal') <= 12, "needs 5-10 exercises (data-quiz/data-reveal)"),
        (count(r'class="[^"]*bibliography') >= 1, "missing bibliography section"),
        (count(r'class="[^"]*conclusion') >= 1, "missing conclusion section"),
        (count(r'class="[^"]*widget') >= 2, "needs >=2 interactive widgets"),
        ('assets/styles.css' in html or '../assets/styles.css' in html, "missing shared stylesheet link"),
        ('widgets.js' in html, "missing shared widgets.js"),
        ('lang="pt-BR"' in html, "html lang must be pt-BR"),
        ('NEXT-SECTION' not in html, "leftover NEXT-SECTION marker"),
        (count(r'Tanenbaum') >= 2, "source refs must cite Tanenbaum"),
    ]
    errs += [msg for ok, msg in checks if not ok]
    if errs:
        print("FAIL:\n - " + "\n - ".join(errs)); sys.exit(1)
    print("OK — all checks passed")

if __name__ == "__main__":
    main(sys.argv[1])
