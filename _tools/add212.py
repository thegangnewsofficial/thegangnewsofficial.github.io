import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 212,' not in a
if 'havanaMalecon' not in a:
    imp="import havanaMalecon from './photos/havana-malecon.jpg';\n"
    anchor_imp='import dhakaParliament'
    i=a.index(anchor_imp); j=a.index('\n', i)+1
    a=a[:j]+imp+a[j:]
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    212: { src: havanaMalecon, alt: 'The Malecon seafront in Havana with waves breaking against the wall', "
       "caption: 'The Malecon in Havana. File photo, not from the events described.', "
       "credit: 'PLBechly, CC BY-SA 4.0, via Wikimedia Commons' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Trump says the US struck a naval shipyard and military facility in Havana to destroy Cuba's drone programme"
detail=("US President Donald Trump said on Monday that the US military and Southern Command launched a precision strike on Cuba to eliminate what he called its offensive drone and missile programme, and that it destroyed a military facility and a naval shipyard in the Port of Havana, where he said Cuba had been building and testing attack drones that could threaten the United States. "
"Trump said the operation was completely successful and that all offensive weapons were destroyed, and warned that any Cuban retaliation would bring a much more powerful attack. Defence Secretary Pete Hegseth said F-35 fighter jets carried out the strikes and that any retaliation would be met with overwhelming force, the BBC reported. "
"US officials told CNN that the strikes hit warehouse units holding missiles and drones, were launched from outside Cuban airspace, and that Washington has told Havana it has no plans for further strikes unless Cuba responds. "
"Cuba's ambassador to Qatar told Al Jazeera that the use of military force against Cuba is an unjustifiable crime and that Cuba has never posed a threat to the United States, and the Kremlin called the strike unprovoked aggression that could hurt US-Russia ties, according to TASS. "
"No independent confirmation of the extent of the damage, or of any casualties, has been published.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["BBC News","https://www.bbc.com/news/live/c3y0xv8jlpgwt"],
["CNN","https://arabic.cnn.com/world/article/2026/12/28/us-struck-several-warehouse-units-in-cuba-official-says"],
["Al Jazeera","https://www.aljazeera.net/news/liveblog/2026/12/28/%D9%83%D9%88%D8%A8%D8%A7-%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%AA%D8%B1%D9%85%D8%A8-%D9%8A%D8%B9%D9%84%D9%86-%D8%B4%D9%86-%D8%B6%D8%B1%D8%A8%D8%A7%D8%AA-%D8%AF%D9%82%D9%8A%D9%82%D8%A9"],
["TASS","https://tass.com/politics/2242023"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 212, section: "Americas", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 211,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 200,')]
assert len(out)==len(lines)-1,(len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
