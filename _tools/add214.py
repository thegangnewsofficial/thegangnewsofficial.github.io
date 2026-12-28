import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 214,' not in a
if 'havanaUsEmbassy' not in a:
    imp="import havanaUsEmbassy from './photos/havana-us-embassy.jpg';\n"
    anchor_imp='import havanaCapitol'
    i=a.index(anchor_imp); j=a.index('\n', i)+1
    a=a[:j]+imp+a[j:]
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    214: { src: havanaUsEmbassy, alt: 'The US embassy building in Havana at night', "
       "caption: 'The US embassy in Havana. File photo, not from the events described.', "
       "credit: 'Bjen78, CC BY 4.0, via Wikimedia Commons' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Cuba breaks off diplomatic relations with Washington and orders US diplomats out after the Havana strike"
detail=("Cuban Foreign Minister Bruno Rodriguez Padilla said at a press conference in Havana that Cuba was suspending diplomatic relations with Washington, would expel US diplomats and would stop accepting deportation flights of Cuban nationals, Politico reported. The Associated Press reported that Cuba severed its remaining diplomatic ties and ordered American diplomats out of Havana, accusing the United States of violating international law, and that the rupture was the most dramatic in the relationship in decades. "
"President Miguel Diaz-Canel said US aircraft attacked at dawn a facility belonging to the Revolutionary Armed Forces network of enterprises, that one person was injured and that firefighters put out a small fire, calling it a limited strike, according to TASS. President Donald Trump said the strikes destroyed a military facility and a naval shipyard in the Port of Havana and were aimed at eliminating Cuba's drone and missile programme, and told NBC News there could be more strikes and that the United States was not finished, while the Associated Press noted it was not clear Cuba has such a programme. "
"Senate Minority Leader Chuck Schumer said neither he nor Congress was consulted, and that the presidency is not a licence to wage war on a whim, USA Today reported. European Commission President Ursula von der Leyen called for maximum restraint and de-escalation, European Council President Antonio Costa raised concerns over the legality of the action, and France's President Emmanuel Macron said the strikes were carried out in violation of international law, according to Euronews and Anadolu Agency, while Mexico's government rejected the use of force and China and Russia condemned the attack. "
"No independent confirmation of the extent of the damage or of the number of casualties has been published.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["Associated Press","https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1"],
["Politico","https://www.politico.com/news/2026/12/28/cuba-suspends-diplomatic-relations-with-the-us-01228251"],
["USA Today","https://www.usatoday.com/story/news/politics/2026/12/28/us-military-strikes-cuba-congress/93394481007/"],
["Euronews","https://www.euronews.com/2026/12/28/eu-urges-trump-to-show-restraint-after-us-strikes-on-cuba"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 214, section: "Americas", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 213,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 202,')]
assert len(out)==len(lines)-1,(len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
