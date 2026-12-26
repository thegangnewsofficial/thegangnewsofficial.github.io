import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 195,' not in a
imp="import lakeChadShore from './photos/lake-chad-shore.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport guantanamoHero from './photos/guantanamo-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    195: { src: guantanamoHero, alt: 'U.S. Naval Station Guantanamo Bay (file photo)', "
       "caption: 'U.S. Naval Station Guantanamo Bay. File photo, not from the events described.', "
       "credit: 'Parlin Color Photo Co. / Wikimedia Commons, public domain' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="US warship seen off Cuba as Washington weighs military action"
detail=("A video filmed from the cruise ship MS Volendam on 24 December and verified by Reuters showed the USS Hershel “Woody” Williams about 12km (7.5 miles) from Playa Covarrubias on Cuba’s northern coast, with passengers reporting helicopters on its deck; the vessel is an expeditionary sea base built as a floating staging hub for helicopters, special operations and command missions. "
"US Southern Command has confirmed a series of maritime and amphibious exercises in the Caribbean, including near its base at Guantanamo Bay, and ABC News reported preparations to send hundreds of troops there, while neither the Pentagon nor Southern Command had publicly confirmed the warship’s role or mission, Anadolu reported. "
"President Donald Trump told NBC News on Christmas Eve that his administration would decide in the coming weeks whether military action against Cuba is necessary, and Reuters reported that Cuba has updated its defence plans and stepped up military preparations. "
"The FAA has rerouted international arrivals bound for Miami-area airports, and some flights to Fort Lauderdale and Opa-locka, onto offshore routes until 9pm Saturday citing unspecified “special operations”; Clash Report, citing the FAA’s operations plan, said the routing matches a VIP flight restriction linked to Trump’s Mar-a-Lago stay and that no FAA, White House, Pentagon or Southern Command statement connects it to Cuba. "
"Washington cut off fuel supplies to Cuba months ago, deepening an economic crisis and devastating the island’s tourism industry.")
assert '"' not in detail and '"' not in name
srcs=[["Al Jazeera","https://www.aljazeera.com/news/2026/12/26/us-warship-spotted-off-cuban-coast-as-fears-of-strike-grow"],
["Anadolu Agency","https://www.aa.com.tr/en/americas/us-naval-warship-seen-near-cuba-as-tensions-mount-report/4171464"],
["CNA / Reuters","https://www.channelnewsasia.com/world/us-warship-spotted-cuba-tension-6737286"],
["Clash Report","https://clashreport.com/world/articles/faa-miami-special-operations-reroute-tied-to-mar-a-lago-vip-flight-restriction-s66n2qz6i"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 195, section: "World", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 194,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 183,')]
assert len(out)==len(lines)-1
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
