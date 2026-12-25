import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import gazaPortHero from './photos/gaza-port-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport kaliningradCathedralHero from './photos/kaliningrad-cathedral-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    186: { src: kaliningradCathedralHero, alt: 'The Königsberg Cathedral in Kaliningrad lit up at night', "
       "caption: 'The Königsberg Cathedral in Kaliningrad. File photo, not from the events described.', "
       "credit: 'Artyom Svetlov / Wikimedia Commons, CC BY 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Russia threatens 'decisive' response as Lithuania weighs tighter Kaliningrad transit rules"
detail=("Russia's Foreign Ministry warned on Thursday that it would give a decisive and comprehensive response to any Lithuanian move to restrict transit between Russia and its Kaliningrad exclave, with spokeswoman Maria Zakharova saying Moscow would take all necessary political, diplomatic and military-technical measures and calling any restriction on links between Russian regions a deliberate hostile act, TASS and Anadolu reported. "
"Vilnius is considering limiting Russian citizens travelling between mainland Russia and Kaliningrad to two designated routes, requiring them to cross Lithuania within 24 hours and enter or leave through the Medininkai and Salcininkai border checkpoints, Interior Minister Martynas Katelynas said this month, according to LRT. "
"Zakharova cited the 2002 EU-Russia joint statement on transit between Kaliningrad and the rest of Russia and a 2004 joint statement on EU enlargement, and Anadolu reported that Moscow also expanded its entry ban on European officials; Lithuania says the proposed rules are meant to strengthen monitoring of Russian travellers, not to block transit.")
assert '"' not in detail and '"' not in name
srcs=[["Anadolu Agency","https://aa.com.tr/en/eurasia/russia-warns-lithuania-of-decisive-response-to-any-restrictions-on-transit-to-kaliningrad/4170531"],
["TASS","https://tass.com/politics/2240701"],
["LRT","https://www.lrt.lt/en/news-in-english/19/3144250/lithuania-considers-restricting-kaliningrad-transit-to-two-routes-and-24-hours"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 186, section: "Europe", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 185,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 174,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'kaliningradCathedralHero' in a)
