import re
s = open('/downloads/gh-site/index.html', encoding='utf-8').read()
arts = re.findall(r'<article class="story">.*?</article>', s, re.S)
print('count', len(arts))
for i, a in enumerate(arts):
    h = re.search(r'<h3>.*?</h3>', a, re.S).group(0)
    print(i, h[:100].replace('\n', ' '))
