from pathlib import Path
p = Path('/downloads/gn3/src/App.tsx')
s = p.read_text()

imp = "import serbiaParliamentHero from './photos/serbia-parliament-hero.jpg';"
assert imp not in s
lines = s.split('\n')
i = [n for n, l in enumerate(lines) if l.startswith('import peruSlideHero')][0]
lines.insert(i + 1, imp)
s = '\n'.join(lines)

marker = [n for n, l in enumerate(s.split('\n')) if l.startswith('const images: Record<number')][0]
lines = s.split('\n')
entry = ("    172: { src: serbiaParliamentHero, alt: 'The National Assembly of Serbia building in Belgrade under a clear blue sky', "
"caption: 'The National Assembly of Serbia in Belgrade. File photo, not from the events described.', "
"credit: 'Stefan Didam - Schmallenberg, CC BY-SA 3.0, via Wikimedia Commons' },")
lines.insert(marker + 1, entry)
s = '\n'.join(lines)

detail = ("Serbia's Student List and student plenary assemblies voted to nominate Dejan Soskic, a former governor of the National Bank of Serbia and an economics professor, as the country's next prime minister, the BBC, the Guardian and Balkan Insight reported on Wednesday. BGNES reported that Soskic won 144 votes in the plenary assemblies and 133 in the Student List, and the BBC noted he is one of very few figures on the list to have run a major Serbian institution. "
"The Guardian reported that the nomination comes two months after protests forced out Aleksandar Vucic and follows an election held after nearly two years of demonstrations, and that it lands in the aftermath of the explosion at the Prva Iskra factory in Baric, which killed 20 people this month. "
"Soskic said he would seek clarification from opposition leader Benjamin Netanyahu on the agreement the former prime minister reached with the United States, according to the Jerusalem Post.")

story = ('    { number: 172, section: "Europe", name: "Serbia\'s student movement nominates Dejan Soskic for prime minister", '
 'detail: "' + detail + '", sources: '
 '[["BBC", "https://www.bbc.com/news/articles/cm4ggdqgv0e1o"], '
 '["The Guardian", "https://www.theguardian.com/world/2026/dec/23/serbia-student-movement-picks-new-pm-dejan-soskic"], '
 '["Balkan Insight", "https://balkaninsight.com/2026/12/23/serbias-student-list-nominates-ex-central-bank-governor-for-pm/bi/"]] },')

anchor = '    { number: 171, section: "Americas"'
assert anchor in s
s = s.replace(anchor, story + '\n' + anchor, 1)

lines = s.split('\n')
idx = [n for n, l in enumerate(lines) if l.strip().startswith('{ number: 160,')]
assert len(idx) == 1, idx
del lines[idx[0]]
p.write_text('\n'.join(lines))
print('ok added 172, removed 160')
