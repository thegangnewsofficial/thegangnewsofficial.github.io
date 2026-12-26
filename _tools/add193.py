import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import hormuzStraitHero from './photos/hormuz-strait-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport christchurchHero from './photos/christchurch-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    193: { src: christchurchHero, alt: 'منظر لوسط مدينة كرايستشيرش في نيوزيلندا', "
       "caption: 'منظر لوسط مدينة كرايستشيرش في نيوزيلندا. صورة أرشيفية وليست من الحريق.', "
       "credit: 'ميشال كلايبان / ويكيميديا كومنز، رخصة CC BY-SA 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Canterbury wildfire held at 2,900 hectares as Christchurch and Selwyn stay under a state of emergency"
detail=("Fire and Emergency New Zealand said crews held the vegetation fire north of West Melton from spreading further overnight, with the fire holding at 2,900 hectares and no further homes lost, RNZ reported. Canterbury district commander Dave Stackhouse said containment lines had been strengthened so the fire would not grow, the weather was much more favourable with a cooler southerly and some rain, and about 100 people were on the ground with air support returning. "
"A local state of emergency was declared for Christchurch and Selwyn District while the blaze burned uncontrolled on both sides of the Waimakariri River, and Christchurch mayor Phil Mauger said the declaration would help coordinate the response and allow evacuations and access restrictions, 1News reported. Firefighters rescued three people trapped at the West Melton Aerodrome at about 1am, 1News said, adding that the number of homes lost was still unknown. "
"Fire and Emergency said evacuated residents could not yet return home, that a plan for their return was under way, and that fully extinguishing the fire would take days because of deep-seated burning in some areas.")
assert '"' not in detail and '"' not in name
srcs=[["RNZ","https://www.rnz.co.nz/news/emergencies/3361170/firefighters-continue-to-battle-west-melton-blaze"],
["1News","https://www.1news.co.nz/2026/12/25/homes-destroyed-as-blaze-continues-to-burn-in-canterbury/"],
["Fire and Emergency New Zealand","https://www.fireandemergency.nz/incidents-and-news/news-and-media/canterbury-fires-update-8/"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 193, section: "World", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 192,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 181,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'christchurchHero' in a)
