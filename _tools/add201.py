import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 201,' not in a
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    201: { src: hormuzHero, alt: 'Sunset over the waters of the Strait of Hormuz', "
       "caption: 'Sunset over the waters of the Strait of Hormuz. File photo, not from the events described.', "
       "credit: 'H-Karimi, CC BY 3.0, via Wikimedia Commons' },\n")
assert anchor in a and 'import hormuzHero' in a
a=a.replace(anchor, anchor+entry,1)
name="Iran says five tankers hit mines near Hormuz, an account that could not be verified"
detail=("Iran's Revolutionary Guards navy said two oil tankers exploded west of the Strait of Hormuz while trying to move oil cargoes covertly under the protection of US fighter aircraft, and the army's navy said three more 'violating' tankers caught fire east of the strait, two of them between 21:40 and 22:45 local time on Friday after switching off their navigation systems, according to statements carried by Sepah News and Xinhua. Across the day, Iranian statements described three, then four, then five tankers ablaze within hours, and Anadolu reported the Guards navy saying the vessels had struck naval mines. "
"The claims could not be independently verified. No casualties or vessel names have been given, and Iran International noted that an AFP analysis published on 19 December found no evidence of vessels striking naval mines in a review of some 200 attacks on commercial shipping, with maritime security experts pointing instead to missile and drone strikes. "
"Iran restricted traffic through the strait on 28 February after US and Israeli strikes on its territory, barring passage for vessels linked to Israel and the United States, and the Guards navy warned that action against what it calls maritime violations would not be limited to the strait's waters. On the same day, Foreign Minister Abbas Araghchi said Tehran was not engaged in serious ceasefire negotiations with Washington and had seen no serious moves from the United States since the midterm elections, Al Jazeera reported.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["Anadolu","https://www.aa.com.tr/en/middle-east/iran-says-another-oil-tanker-catches-fire-after-striking-mine-near-strait-of-hormuz/4171603"],
["Iran International","https://www.iranintl.com/en/202612260274"],
["Xinhua","https://english.news.cn/20261226/11a01865df3f403b90aa827825c5e127/c.html"],
["Al Jazeera","https://www.aljazeera.com/news/liveblog/2026/12/26/iran-war-live-air-strike-hits-vessel-at-yemens-houthi-run-ras-isa-port?update=5277929"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 201, section: "Iran", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 200,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 189,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
