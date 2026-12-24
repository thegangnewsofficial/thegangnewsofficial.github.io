import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import basraTankerHero from './photos/basra-tanker-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport kyivMaidanHero from './photos/kyiv-maidan-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    176: { src: kyivMaidanHero, alt: 'Maidan Nezalezhnosti, the central square of Kyiv, with the Independence Monument in the background', "
       "caption: 'Maidan Nezalezhnosti in central Kyiv. File photo, not from this week.', "
       "credit: 'Andrew Milligan sumo, CC BY 2.0, via Wikimedia Commons' },\n")
a=a.replace(anchor, anchor+entry,1)
name="Two-day Christmas ceasefire between Russia and Ukraine takes effect"
detail=("A 48-hour Christmas ceasefire between Russia and Ukraine took effect at 23:00 Kyiv time on Wednesday (21:00 GMT), the first of three US-backed truces over the holiday period, with the others covering New Year and Orthodox Christmas. "
"Both countries' defence ministries said shortly after it began that they would observe the agreement, but both also said they would respond to violations, the BBC reported. "
"The truce followed a day of heavy Russian strikes: Ukrainian authorities reported at least 16 people killed across the country in the previous 24 hours, including nine in Zaporizhzhia, where a 34-year-old woman and her two daughters aged 11 and 13 were among the dead, according to the BBC; the Kyiv Independent put the toll at 15 killed and 66 injured as of Wednesday. "
"David Arakhamia, head of President Volodymyr Zelensky's parliamentary faction, announced the updated schedule, saying each of the three ceasefires would run for 48 hours from 23:01 Kyiv time, and that it followed additional consultations with the Russian side. "
"The BBC reported that the deal was backed by US President Donald Trump, who held separate calls with both leaders earlier in December, and that Zelensky has said Ukraine's position is that it should not return to war after this ceasefire. Russia launched its full-scale invasion of Ukraine in February 2022.")
srcs=[["BBC News","https://www.bbc.com/news/articles/c9m228j70d4go"],
["The Kyiv Independent","https://kyivindependent.com/christmas-ceasefire-to-begin-at-11-01-p-m-kyiv-time-as-russias-mass-attack-continues/"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 176, section: "Europe", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 175,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 164,')]
assert len(out)==len(lines)-1
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
