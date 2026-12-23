from pathlib import Path
p = Path('/downloads/gn3/src/App.tsx')
s = p.read_text()

imp = "import peruSlideHero from './photos/peru-slide-hero.jpg';"
assert imp not in s
lines = s.split('\n')
i = [n for n, l in enumerate(lines) if l.startswith('import eastwoodHero')][0]
lines.insert(i + 1, imp)
s = '\n'.join(lines)

marker = [n for n, l in enumerate(s.split('\n')) if l.startswith('const images: Record<number')][0]
lines = s.split('\n')
entry = ("    171: { src: peruSlideHero, alt: 'A red steel bridge carrying a paved road through green hills in San Gaban, Peru', "
"caption: 'The Puente Lechemayo bridge in San Gaban, Puno region, on the Interoceanic Highway. File photo, not from the events described.', "
"credit: 'Amazonia Puno - Madre de Dios, CC BY 2.0, via Wikimedia Commons' },")
lines.insert(marker + 1, entry)
s = '\n'.join(lines)

detail = ("At least 31 people died when a mudslide buried cars and buses on the Interoceanic Highway in Peru's southern Puno region, Agence France-Presse reported on Wednesday, up from the 23 deaths that the Associated Press, the BBC and Al Jazeera reported a day earlier, when about 100 people were injured. The mudslide struck the municipality of San Gaban on Monday night and swept vehicles towards a river. "
"Peru's transport minister, Jose Angello Tangherlini, said 2.4km of the highway were affected, according to the state news agency Andina, and rescue teams were still searching the wreckage on Wednesday. The Associated Press reported that officials linked the heavy rain to El Nino conditions. "
"El Comercio reported that the disaster might have been avoided: it said warnings had not been heeded even though the highway had been restricted after an earlier mudslide, and that the mud carried vehicles about 150 metres.")

story = ('    { number: 171, section: "Americas", name: "Peru mudslide on the Interoceanic Highway kills at least 31", '
 'detail: "' + detail + '", sources: '
 '[["AFP", "https://www.afp.com/en/least-31-dead-new-peru-mudslide-linked-el-nino"], '
 '["Associated Press", "https://apnews.com/article/peru-landslide-san-gaban-deaths-3c312d4b018f6a3f7376697f5b7a1d28"], '
 '["Andina", "https://andina.pe/agencia/noticia-puno-huaico-san-gaban-deja-23-fallecidos-120-heridos-y-afecta-24-km-carretera-1104685.aspx"], '
 '["El Comercio", "https://elcomercio.pe/lima/sucesos/tragedia-en-puno-23-fallecidos-tras-caida-de-buses-que-fueron-arrastrados-por-huaico-en-la-carretera-interoceanica-noticia/"]] },')

anchor = '    { number: 170, section: "Culture"'
assert anchor in s
s = s.replace(anchor, story + '\n' + anchor, 1)

lines = s.split('\n')
for num in (159, 151, 152, 153):
    idx = [n for n, l in enumerate(lines) if l.strip().startswith('{ number: %d,' % num)]
    assert len(idx) == 1, (num, idx)
    del lines[idx[0]]
p.write_text('\n'.join(lines))
print('ok added 171, removed 159,151,152,153')
