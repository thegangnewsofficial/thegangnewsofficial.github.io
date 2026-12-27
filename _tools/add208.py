import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 208,' not in a
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    208: { src: baalbek, alt: 'The Roman ruins at Baalbek in eastern Lebanon', "
       "caption: 'Baalbek in eastern Lebanon. File photo, not from the events described.', "
       "credit: 'Vyacheslav Argenberg, CC BY 4.0, via Wikimedia Commons' },\n")
assert anchor in a
imp="import lakeChadShore from './photos/lake-chad-shore.jpg';\n"
assert imp in a and 'import baalbek' not in a
a=a.replace(imp, imp+"import baalbek from './photos/baalbek.jpg';\n",1)
a=a.replace(anchor, anchor+entry,1)
name="Israel strikes eastern Lebanon after killing a Hezbollah commander, who vows dangerous consequences"
detail=("Israel carried out a series of airstrikes in Lebanon's eastern Bekaa region on Sunday, including two on a building in the village of Nabi Chit that followed an Israeli evacuation warning, the first in Lebanon since early September, the Guardian reported. "
"Israeli military officials said the targets included a weapons storage facility and components at a military site they said had been used for missile production. "
"In Beirut, Ali Damoush, head of Hezbollah's executive council, told the funeral of military commander Mohammad Ali Sharaf, also known as Abu Issa, that the killing opens a new phase in Lebanon and the region and would have dangerous consequences and repercussions. He vowed to keep up weeks-long protests against the government's decisions on Hezbollah's weapons, Arab News reported. "
"L'Orient Today reported that Hezbollah suspended an 18-hour blockade of roads to Beirut airport so supporters could attend the funeral, and that supporters blocked roads in Beirut and the Bekaa again on Sunday evening. "
"Lebanon's president and prime minister condemned the strikes, and the Lebanese army denied Israeli claims that buildings in Nabi Sheet were used for military purposes.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["The Guardian","https://www.theguardian.com/world/2026/dec/27/israel-escalates-military-action-in-lebanon-with-airstrikes-aimed-at-hezbollah"],
["Arab News","https://www.arabnews.com/middle-east/hezbollah-says-commanders-killing-will-have-dangerous-consequences-vows-more-protests-3017897"],
["L'Orient Today","https://today.lorientlejour.com/article/1558909/hezbollah-suspends-beirut-airport-blockade-to-allow-military-chiefs-funeral.html"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 208, section: "Lebanon", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 207,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 196,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
