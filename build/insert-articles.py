import json, os, sys
p = '/Users/fitbudd/globalbusinessnewstoday/js/articles-data.js'
spec = json.load(open(sys.argv[1]))
s = open(p).read()
blocks = []
for a in spec:
    # Draft files are resolved relative to the spec JSON, so the script can run from any directory.
    content = open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), a['file'])).read().rstrip('\n')
    for bad in ['`', '${', '—']:
        assert bad not in content, (a['file'], bad)
        assert bad not in a['title'] + a['excerpt'] + a['alt'], (a['id'], bad)
    assert len(a['excerpt']) <= 160, a['id']
    assert len(a.get('seoTitle', '')) <= 60, a['id']
    assert ('id: "%s"' % a['id']) not in s, 'duplicate ' + a['id']
    j = json.dumps
    blocks.append(f'''  {{
    id: {j(a['id'])},
    title: {j(a['title'])},
''' + (f"    seoTitle: {j(a['seoTitle'])},\n" if a.get('seoTitle') else '') + f'''    excerpt: {j(a['excerpt'])},
    category: {j(a['category'])},
    categorySlug: {j(a['slug'])},
    author: {{
      name: "GBNT Newsroom",
      type: "Organization",
      avatar: "/assets/icon-192.png"
    }},
    publishedAt: {j(a['date'])},
''' + (f"    updatedAt: {j(a['updatedAt'])},\n" if a.get('updatedAt') else '') + (f"    lang: {j(a['lang'])},\n" if a.get('lang') else '') + f'''    readTime: {j(a['read'])},
    image: "https://images.unsplash.com/{a['img']}?auto=format&fit=crop&w=1200&q=80",
    imageAlt: {j(a['alt'])},
    isTrending: {'true' if a.get('trending') else 'false'},
    categoryInUrl: true,
''' + ('    evergreen: true,\n' if a.get('evergreen') else '') + f'''    views: 0,
    tags: {j(a['tags'])},
    content: `
{content}
    `
  }},
''')
marker = 'const ARTICLES = [\n'
assert marker in s
s = s.replace(marker, marker + ''.join(blocks), 1)
open(p, 'w').write(s)
print('inserted', len(blocks))
