import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 213,' not in a
if 'havanaCapitol' not in a:
    imp="import havanaCapitol from './photos/havana-capitol.jpg';\n"
    anchor_imp='import havanaMalecon'
    i=a.index(anchor_imp); j=a.index('\n', i)+1
    a=a[:j]+imp+a[j:]
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    213: { src: havanaCapitol, alt: 'El Capitolio and classic American cars on the Paseo del Prado in Havana', "
       "caption: 'El Capitolio and classic cars in Havana. File photo, not from the events described.', "
       "credit: 'Fraganda, CC BY-SA 4.0, via Wikimedia Commons' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="US allies and rivals break with Washington over the Cuba strike as Havana reports one person hurt"
detail=("Cuban President Miguel Diaz-Canel said US military aircraft attacked at dawn a facility belonging to the Revolutionary Armed Forces network of enterprises, damaging its infrastructure, that one person was injured and that firefighters put out a small fire, and called it a limited strike, TASS reported. "
"President Donald Trump said the strikes destroyed a military facility and a naval shipyard in the Port of Havana and were meant to eliminate Cuba's drone and missile programme, while the Associated Press reported it was not clear whether Cuba has such a programme and that US military officials had not publicly highlighted military threats from the island during Trump's time in office. "
"France's President Emmanuel Macron said the US action was carried out in violation of international law, that military interference never produces the change that only peoples lead for themselves, and urged Washington to show restraint, Anadolu Agency reported. "
"Mexico's government rejected the use of force against Cuba and called for an immediate end to military actions, with President Claudia Sheinbaum asking for full and unconditional respect for Cuba's sovereignty and territorial integrity. "
"US lawmakers from both parties demanded answers, with Republican Senator Mike Lee questioning why neither an authorisation for the use of military force nor a declaration of war had been sought and Democratic Representative Pramila Jayapal calling the attack an illegal, dangerous escalation, Anadolu Agency reported. "
"The US Federal Aviation Administration barred US air carriers from the Havana Flight Information Region at all altitudes from 0700GMT to 1900GMT on Monday, citing risks from ongoing military activity. No independent confirmation of the extent of the damage or of any casualties has been published.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["Associated Press","https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1"],
["TASS","https://tass.com/world/2242205"],
["Anadolu Agency","https://www.aa.com.tr/en/europe/france-says-us-strikes-on-cuba-violate-international-law/4173490"],
["Al Jazeera","https://www.aljazeera.net/news/liveblog/2026/12/28/%D9%83%D9%88%D8%A8%D8%A7-%D9%85%D8%A8%D8%A7%D8%B4%D8%B1-%D8%AA%D8%B1%D9%85%D8%A8-%D9%8A%D8%B9%D9%84%D9%86-%D8%B4%D9%86-%D8%B6%D8%B1%D8%A8%D8%A7%D8%AA-%D8%AF%D9%82%D9%8A%D9%82%D8%A9"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 213, section: "Americas", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 212,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 201,')]
assert len(out)==len(lines)-1,(len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
