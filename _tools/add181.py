import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import dubaiBanksHero from './photos/dubai-banks-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport malaysiaParliamentHero from './photos/malaysia-parliament-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    181: { src: malaysiaParliamentHero, alt: 'The Malaysian Houses of Parliament building in Kuala Lumpur with its gardens', "
       "caption: 'File photo of the Malaysian Houses of Parliament in Kuala Lumpur, not from the event.', "
       "credit: 'CEphoto, Uwe Aranas / Wikimedia Commons, CC BY-SA 3.0' },\n")
a=a.replace(anchor, anchor+entry,1)
name="Malaysia’s UMNO defies the king and declares itself part of the opposition"
detail=("UMNO secretary-general Asyraf Wajdi Dusuki said on 24 December that its seven ministers and five deputy ministers had already submitted formal resignation letters to Prime Minister Anwar Ibrahim, and that under Articles 43(5) and 43A(3) of the Federal Constitution they are “no longer in the federal government”. "
"The statement came hours after King Sultan Ibrahim Iskandar rejected the resignations and ordered Barisan Nasional ministers and deputy ministers to stay on to keep the administration stable, saying Anwar’s government can serve until the end of its term. "
"UMNO, which pulled its support from the unity government this week citing a loss of confidence in Anwar, said it now sits in the opposition bloc, will hold talks with other opposition parties and has called a special general assembly on 9 January to set its direction. "
"The Straits Times reported that Anwar still has 126 MPs behind him, enough for a simple majority, with the next general election due by 2028; the palace and the prime minister’s office have not said how the constitutional standoff will be resolved.")
srcs=[["CNA","https://www.channelnewsasia.com/asia/umno-maintains-ministers-resigned-king-decree-6735801"],
["Al Jazeera","https://www.aljazeera.com/news/2026/12/24/malaysia-king-orders-ministers-who-resigned-to-stay-on-amid-political-row"],
["The Straits Times","https://www.straitstimes.com/asia/se-asia/malaysian-king-decrees-for-bn-ministers-deputy-ministers-to-stay-for-the-sake-of-country-stability"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 181, section: "Asia", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 180,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 169,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('images keys:',re.findall(r'^    (\d+): \{ src:',a,re.M)[:14])
print('imports ok:', 'malaysiaParliamentHero' in a)
