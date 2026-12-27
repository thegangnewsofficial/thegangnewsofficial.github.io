import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 205,' not in a
assert 'dhakaParliament' not in a
# import
imp="import baghdadTigris from './photos/baghdad-tigris.jpg';\n"
assert imp in a
a=a.replace(imp, imp+"import dhakaParliament from './photos/dhaka-parliament.jpg';\n",1)
# images map entry
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    205: { src: dhakaParliament, alt: 'The National Parliament House of Bangladesh in Dhaka at night', "
       "caption: 'The National Parliament House in Dhaka. File photo, not from the events described.', "
       "credit: 'Rizwan Ahmed, CC0, via Wikimedia Commons' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Bangladesh prepares to arrest Sheikh Hasina as her party says she will return Monday"
detail=("Sheikh Hasina, 79, ousted in the 2024 student-led uprising, will cross into Bangladesh from India at the Benapole land crossing on the morning of 28 December, her Awami League party said in its first official statement confirming the return, calling on supporters to gather in large numbers to ensure her safe passage. "
"Bangladesh's chief prosecutor, Md Aminul Islam, said after inspecting security at the border that anyone on the frontier wanted under the crimes against humanity law will be arrested at once and sent to Dhaka, AFP reported. Hasina was sentenced to death in absentia by a tribunal over the crackdown on protesters in 2024. "
"Bangladesh has tightened security at Benapole and a 12-member International Crimes Tribunal team was due at the crossing on Sunday, The Indian Express reported, while Awami League general secretary Obaidul Quader said she will return regardless and claimed that 62 to 65 percent of Bangladeshis supported her, a figure not independently verified. "
"The government has said she should be extradited by India rather than return; the reports reviewed did not include comment from Indian authorities on the plan. Hasina's party has been banned since she fled in August 2024.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["AFP","https://www.afp.com/en/hasina-will-be-arrested-immediately-if-she-returns-bangladesh-chief-prosecutor"],
["Reuters via SCMP","https://www.scmp.com/news/asia/south-asia/article/3379366/bangladesh-ex-pm-hasina-plans-return-monday-india-her-party-says"],
["The Indian Express","https://indianexpress.com/article/world/bangladesh-tightens-border-security-arrest-plan-for-hasina-return-from-india-11022284/"],
["Dawn","https://www.dawn.com/news/2053731"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 205, section: "Bangladesh", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 204,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 193,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
