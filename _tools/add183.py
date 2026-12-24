import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import tripoliAirportHero from './photos/tripoli-airport-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport lusakaCairoRoadHero from './photos/lusaka-cairo-road-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    183: { src: lusakaCairoRoadHero, alt: 'Shops and parked cars along Cairo Road in central Lusaka, Zambia', "
       "caption: 'File photo of Cairo Road in central Lusaka, not from the event.', "
       "credit: 'Mutinondo / Wikimedia Commons, CC BY-SA 4.0' },\n")
a=a.replace(anchor, anchor+entry,1)
name="Zambia’s parliament opens the door to scrapping presidential term limits"
detail=("Zambia’s National Assembly adopted a motion on Tuesday urging the government to prepare a constitutional amendment that would remove the two-term limit on presidents, despite a walkout by some opposition legislators. "
"The motion was sponsored by Chifubu MP Kondwani Winga, an independent, and followed public petitions seeking an end to term limits, longer terms for MPs and other constitutional changes, The EastAfrican reported. "
"Under the current constitution President Hakainde Hichilema, returned to office in August after a disputed election, is due to leave in 2031; no amendment bill has been introduced, and he has not publicly said he wants a third term. "
"Civil society groups, constitutional lawyers and opposition politicians have opposed the move, which recalls 2001, when a third-term bid by then-president Frederick Chiluba was defeated; Africanews reported that the justice minister would present a bill no earlier than 2027 and that it would need a large parliamentary majority.")
srcs=[["The EastAfrican","https://www.theeastafrican.co.ke/tea/news/southern-africa/zambia-mps-open-door-to-scrapping-presidential-term-limits-11258676"],
["Africanews","https://www.africanews.com/2026/12/23/zambian-parliament-calls-for-end-to-presidential-term-limits/"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 183, section: "Africa", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 182,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 171,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'lusakaCairoRoadHero' in a)
