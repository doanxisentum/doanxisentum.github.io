#!/usr/bin/env python3
"""사이트 기준 주소(베이스 URL)를 바꾼다. 기존 베이스만 치환하고 경로(img/og.jpg 등)는 보존.
사용: python3 set_base.py https://org.github.io/"""
import sys, re
base = sys.argv[1] if sys.argv[1].endswith('/') else sys.argv[1] + '/'
s = open('index.html', encoding='utf-8').read()
# 이전 베이스(host+첫 경로 세그먼트) 탐지: 알려진 패턴만 교체
old = set(re.findall(r'https://[a-z0-9.\-]+github\.io/(?:[a-z0-9\-]+/)?', s))
old |= set(re.findall(r'https://doanxi-sentumriche\.netlify\.app/', s))
for o in sorted(old, key=len, reverse=True):
    s = s.replace(o, base)
open('index.html', 'w', encoding='utf-8').write(s)
open('robots.txt','w',encoding='utf-8').write("User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % base)
open('sitemap.xml','w',encoding='utf-8').write(
  '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  '  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-17</lastmod>\n    <changefreq>daily</changefreq>\n    <priority>1.0</priority>\n  </url>\n</urlset>\n' % base)
print('base ->', base)
