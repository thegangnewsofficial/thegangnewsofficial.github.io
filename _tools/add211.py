import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 211,' not in a
assert 'dhakaParliament' in a
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    211: { src: dhakaParliament, alt: 'The National Parliament House of Bangladesh in Dhaka at night', "
       "caption: 'The National Parliament House in Dhaka. File photo, not from the events described.', "
       "credit: 'Rizwan Ahmed, CC0, via Wikimedia Commons' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Sheikh Hasina reaches the border and tries to return to Bangladesh, where she faces a death sentence"
detail=("Bangladesh's ousted prime minister Sheikh Hasina arrived at the Petrapole-Benapole crossing with India on Monday and set out to enter the country she fled in 2024, despite a death sentence passed in absentia over a deadly crackdown on protesters and warnings from authorities in Dhaka that she will be arrested if she crosses, the BBC and Reuters reported. "
"Hasina, 79, Bangladesh's longest-serving leader, smiled and waved to reporters as she stepped out of a car at Benapole, Reuters reported. The BBC quoted her as saying before the journey that a death warrant does not frighten her, and that she was going back to reclaim people's right to vote, their freedom to speak and their right to live without fear. "
"Her attempt to return followed a day of violence across the country: a police officer was shot dead in Jashore and dozens of people were injured in unrest blamed on supporters of her activity-banned Awami League, with the broadcaster NDTV putting the death toll at three and the home minister saying attacks on law-enforcement agencies would not be tolerated. "
"Al Jazeera reported that Bangladeshi authorities say she will be arrested immediately if she enters, and that her party says she intends to cross at Benapole.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["BBC News","https://www.bbc.com/news/live/ckjwwdlvpxzyt"],
["Reuters via Dawn","https://www.dawn.com/news/2054337/ousted-bangladesh-pm-sheikh-hasina-nears-border-for-risky-return-as-deadly-violence-erupts"],
["Al Jazeera","https://www.aljazeera.com/news/liveblog/2026/12/28/live-bangladesh-sheikh-hasina"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 211, section: "Asia", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 210,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 199,')]
assert len(out)==len(lines)-1,(len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
