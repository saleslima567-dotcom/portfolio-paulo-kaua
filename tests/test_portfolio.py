import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://portfolio-paulo-kaua.paulokauan.workers.dev'
PAGES = [ROOT / 'index.html', *sorted((ROOT / 'projetos').glob('*/index.html'))]

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

class PortfolioTests(unittest.TestCase):
    def test_semantic_structure(self):
        self.assertEqual(len(PAGES), 4)
        for path in PAGES:
            with self.subTest(path=path):
                p = Page(path)
                for tag in ('h1', 'main', 'nav', 'footer'):
                    self.assertEqual(sum(t == tag for t, _ in p.tags), 1)
                self.assertEqual(p.tags[0][1]['lang'], 'pt-BR')
                ids = [a['id'] for _, a in p.tags if 'id' in a]
                self.assertEqual(len(ids), len(set(ids)))
                for t,a in p.tags:
                    if 'aria-labelledby' in a:
                        for ident in a['aria-labelledby'].split():
                            self.assertIn(ident, ids)

    def test_local_links_and_images(self):
        for path in PAGES:
            for t,a in Page(path).tags:
                if t == 'img':
                    self.assertTrue(a.get('alt'))
                    self.assertTrue(int(a['width']) > 0 and int(a['height']) > 0)
                for key in ('src','href'):
                    value = a.get(key,'')
                    u = urlsplit(value)
                    if not value or u.scheme or u.netloc:
                        continue
                    dest = (path.parent / unquote(u.path)).resolve() if u.path else path
                    if dest.is_dir():
                        dest /= 'index.html'
                    self.assertTrue(dest.is_file(), (path,value))
                    if u.fragment and dest.suffix == '.html':
                        self.assertIn(u.fragment, [v.get('id') for _,v in Page(dest).tags], (path,value))

    def test_metadata_and_theme(self):
        for path in PAGES:
            p = Page(path)
            self.assertTrue(any(t=='button' and a.get('class')=='theme-switch' and 'hidden' in a and a.get('aria-label') for t,a in p.tags))
            expected = BASE + '/' + (str(path.parent.relative_to(ROOT)).replace('\\','/')+'/' if path.parent != ROOT else '')
            self.assertTrue(any(t=='link' and a.get('rel')=='canonical' and a.get('href')==expected for t,a in p.tags))
            for prop in ('og:title','og:description','og:url','og:image'):
                self.assertTrue(any(t=='meta' and a.get('property')==prop and a.get('content') for t,a in p.tags))
        self.assertIn('prefers-reduced-motion: reduce',(ROOT/'style.css').read_text())

    def test_sitemap_and_security(self):
        ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
        locs={n.text for n in ET.parse(ROOT/'sitemap.xml').findall('s:url/s:loc',ns)}
        self.assertEqual(locs,{BASE+'/',*(BASE+'/projetos/'+p.parent.name+'/' for p in PAGES[1:])})
        self.assertIn('Sitemap: '+BASE+'/sitemap.xml',(ROOT/'robots.txt').read_text())
        headers=(ROOT/'_headers').read_text()
        for value in ('frame-ancestors \'none\'','script-src \'self\'','X-Content-Type-Options: nosniff','X-Frame-Options: DENY'):
            self.assertIn(value,headers)

if __name__ == '__main__':
    unittest.main()
