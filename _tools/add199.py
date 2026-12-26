import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 199,' not in a
imp="import baghdadGreenZone from './photos/baghdad-green-zone.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport kyivDnipro from './photos/kyiv-dnipro.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    199: { src: kyivDnipro, alt: 'File photo: the Dnipro river and a bridge in Kyiv at sunrise', "
       "caption: 'File photo of the Dnipro river in Kyiv, not from the events described.', "
       "credit: 'Moahim / Wikimedia Commons, CC BY-SA 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Russian strikes leave more than 3,000 Kyiv buildings without heat as the truce ends"
detail=("Russian forces struck Kyiv less than an hour after a 48-hour Christmas ceasefire expired, killing at least one person and wounding 13, President Volodymyr Zelensky said on Saturday, according to AFP and CNBC. The Guardian reported that the capital was hit by missiles shortly after the truce ended. "
"More than 3,000 residential apartment blocks in Kyiv were left without heating in near-freezing temperatures, Zelensky said, and Interfax-Ukraine reported that Russia fired 11 ballistic missiles in the attack. The president said crews were working to restore heat to the affected buildings. "
"The 48-hour ceasefire had been the first of the war and had held over Christmas on both sides. The strikes came on the same day that Finland accused Russia of a new violation of its airspace and Poland said its fighter jets intercepted a Russian Il-20 reconnaissance aircraft over the Baltic Sea, with Warsaw calling the flight a provocation.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["AFP","https://www.afp.com/en/thousands-without-heating-kyiv-russia-resumes-strikes"],
["The Guardian","https://www.theguardian.com/world/2026/dec/26/kyiv-hit-missiles-after-christmas-ceasefire-ends-russia"],
["Interfax-Ukraine","https://en.interfax.com.ua/news/general/1258228.html"],
["CNBC","https://www.cnbc.com/2026/12/26/russia-kyiv-ukraine-christmas-ceasefire-ends.html"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 199, section: "Ukraine", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 198,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 187,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
