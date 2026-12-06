import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.p = Page()
        self.p.feed((ROOT / 'index.html').read_text(encoding='utf-8'))
    def test_semantic_structure(self):
        for tag in ('h1', 'main', 'nav', 'footer'):
            self.assertEqual(sum(t == tag for t, _ in self.p.tags), 1)
        self.assertEqual(self.p.tags[0][1]['lang'], 'pt-BR')
        ids = [a['id'] for _, a in self.p.tags if 'id' in a]
        self.assertEqual(len(ids), len(set(ids)))
        for t, a in self.p.tags:
            if t == 'a' and a.get('href', '').startswith('#'):
                self.assertIn(a['href'][1:], ids)
            if 'aria-labelledby' in a:
                for ident in a['aria-labelledby'].split():
                    self.assertIn(ident, ids)
    def test_local_assets_and_images(self):
        for t, a in self.p.tags:
            if t == 'img':
                self.assertTrue(a.get('alt'))
                self.assertTrue(int(a['width']) > 0 and int(a['height']) > 0)
            for key in ('src', 'href'):
                value = a.get(key, '')
                if value and not value.startswith('#') and not urlsplit(value).scheme and not value.startswith('//'):
                    self.assertTrue((ROOT / value).is_file(), value)
    def test_project_and_theme(self):
        ids = {a.get('id') for _, a in self.p.tags}
        self.assertTrue({'learnplay', 'inventario', 'inventory-guard'} <= ids)
        self.assertTrue(any(t == 'button' and a.get('class') == 'theme-switch' and 'hidden' in a and a.get('aria-label') for t,a in self.p.tags))
        self.assertIn('prefers-reduced-motion: reduce', (ROOT / 'style.css').read_text())
        self.assertTrue(any(t == 'link' and a.get('rel') == 'canonical' and a.get('href') == 'https://portfolio-paulo-kaua.paulokauan.workers.dev/' for t,a in self.p.tags))
if __name__ == '__main__':
    unittest.main()
