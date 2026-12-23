from pathlib import Path
p = Path('/downloads/gn3/src/App.tsx')
s = p.read_text()

imp = "import eastwoodHero from './photos/eastwood-hero.jpg';"
assert imp not in s
lines = s.split('\n')
i = [n for n, l in enumerate(lines) if l.startswith('import chipsHero')][0]
lines.insert(i + 1, imp)
s = '\n'.join(lines)

marker = [n for n, l in enumerate(s.split('\n')) if l.startswith('const images: Record<number')][0]
lines = s.split('\n')
entry = ("    170: { src: eastwoodHero, alt: 'Clint Eastwood speaking at a public event in 2011', "
"caption: 'Clint Eastwood in 2011. File photo, not from the events described.', "
"credit: 'Erin A. Kirk-Cuomo, Public domain, via Wikimedia Commons' },")
lines.insert(marker + 1, entry)
s = '\n'.join(lines)

detail = ("Clint Eastwood, the actor who became the silent gunslinger of the spaghetti westerns and later a two-time Oscar-winning director, died on Tuesday at his ranch in Carmel, California, his family spokesperson Susie Arons said in a statement. He was 96. The BBC reported that his representative said he “passed away peacefully” at the ranch, and that he is survived by eight children, nine grandchildren and his sister Jeanne Bernhardt. The Associated Press reported that he died of natural causes. "
"Born Clinton Eastwood Jr in San Francisco on 31 May 1930, he was drafted during the Korean War and was spotted by a Universal Pictures executive while working as a lifeguard at a California army base, the BBC reported. His breakthrough came in 1958, and the roles that made him a star were the Man with No Name in Sergio Leone’s westerns and Inspector “Dirty” Harry Callahan, the Associated Press reported. He went on to direct Unforgiven, Mystic River, Million Dollar Baby and Letters from Iwo Jima, the BBC reported, and served a term as mayor of Carmel. "
"Tributes came from across Hollywood. Steven Spielberg and Morgan Freeman led the tributes, the Guardian reported, and Arnold Schwarzenegger said he knew Eastwood before he ever set foot in America: “The poncho. The cigar. The squint.”")

story = ('    { number: 170, section: "Culture", name: "Clint Eastwood, actor and Oscar-winning director, dies at 96", '
 'detail: "' + detail + '", sources: '
 '[["Associated Press", "https://apnews.com/article/clint-eastwood-died-71c7109f48464406a64c1347ecdfbb63"], '
 '["BBC", "https://www.bbc.com/news/articles/cle0xl2xxx7o"], '
 '["The Guardian", "https://www.theguardian.com/film/2026/dec/23/clint-eastwood-actor-director-death-tributes-film"]] },')

anchor = '    { number: 169, section: "Technology"'
assert anchor in s
s = s.replace(anchor, story + '\n' + anchor, 1)

lines = s.split('\n')
idx = [n for n, l in enumerate(lines) if l.strip().startswith('{ number: 158,')]
assert len(idx) == 1, idx
del lines[idx[0]]
p.write_text('\n'.join(lines))
print('ok added 170, removed 158 at line', idx[0])
