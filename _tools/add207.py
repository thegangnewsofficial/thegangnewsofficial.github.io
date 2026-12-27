import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 207,' not in a
assert 'lakeChadShore' in a
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    207: { src: lakeChadShore, alt: 'The shore of Lake Chad', "
       "caption: 'The shore of Lake Chad. File photo, not from the events described.', "
       "credit: 'Coolthoom1, CC BY-SA 4.0, via Wikimedia Commons' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Boko Haram kills 56 Chadian soldiers in an attack near the Niger border, army says"
detail=("Chad's army said Boko Haram fighters killed 56 Chadian soldiers and wounded 145 in an attack on a military patrol in the Lake Chad region near the border with Niger on Thursday, with fighting lasting nearly five hours. "
"Military spokesman Gen Chanane Issakha Acheikha said on state television that more than 200 Boko Haram members were killed, including four senior leaders, and 79 were wounded, the BBC, the Associated Press and Al Jazeera reported. The group's casualty figures could not be independently verified. "
"Acheikha said the area commander, Gen Baradine Souleymane Ahmat, was among the wounded. "
"President Mahamat Idriss Deby, visiting wounded soldiers in hospital on Saturday, said the army was pursuing fighters he said had fled towards neighbouring Niger. "
"The African Union and France condemned the attack, Al Jazeera reported. The Lake Chad region, which borders Nigeria, Chad, Niger and Cameroon, has seen repeated cross-border attacks on Chadian forces for more than a decade.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["BBC","https://www.bbc.com/news/articles/cm700e9dg8xwo"],
["AP","https://apnews.com/article/chad-boko-haram-soldiers-killed-7d6c29d23b1cfffc204b7e7ec250dc31"],
["Al Jazeera","https://www.aljazeera.com/news/2026/12/26/chad-says-56-soldiers-killed-in-boko-haram-attack"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 207, section: "Africa", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 206,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 195,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
