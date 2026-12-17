#!/usr/bin/env python3
"""사이트 기준 주소(베이스 URL)를 한 번에 바꾼다. 사용: python3 set_base.py https://org.github.io/"""
import sys, re, json
base = sys.argv[1]
if not base.endswith('/'):
    base += '/'
s = open('index.html', encoding='utf-8').read()
s = re.sub(r'https://[a-z0-9.\-]+github\.io/[^"]*?(?=["\s])', base, s)
s = re.sub(r'https://[a-z0-9.\-]+github\.io/doanxi-sentumriche/', base, s)
s = re.sub(r'https://doanxi-sentumriche\.netlify\.app/', base, s)
open('index.html', 'w', encoding='utf-8').write(s)
open('robots.txt','w',encoding='utf-8').write("User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % base)
open('sitemap.xml','w',encoding='utf-8').write(
  '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  '  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-17</lastmod>\n    <changefreq>daily</changefreq>\n    <priority>1.0</priority>\n  </url>\n</urlset>\n' % base)
print('base ->', base)
