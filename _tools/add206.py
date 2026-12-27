import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 206,' not in a
assert 'karachev' not in a
imp="import baghdadTigris from './photos/baghdad-tigris.jpg';\n"
assert imp in a
a=a.replace(imp, imp+"import karachev from './photos/karachev.jpg';\n",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    206: { src: karachev, alt: 'A riverbank on the edge of Karachev in Russia\\'s Bryansk region', "
       "caption: 'Karachev in Russia\\'s Bryansk region. File photo, not from the events described.', "
       "credit: 'Anatoly Tarantsov, CC BY 3.0, via Wikimedia Commons' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Ukraine says it hit a Russian plant making Iskander and Kinzhal parts with its own missiles"
detail=("President Volodymyr Zelensky said Ukrainian forces struck the Elektrodetal plant in Russia's Bryansk region, which he said makes key components for the Iskander and Kinzhal missiles Russia uses against Ukrainian cities, the Kyiv Post reported. "
"He said it was the first time Ukraine hit a target inside Russia relying only on Ukrainian missile and ballistic capabilities, using a mix of FP-5, Neptune, Sapsan and FP-7 missiles. The defence company Fire Point said its FP-7 ballistic missiles were used against the plant in Karachev. "
"Ukraine's air force said Russia launched 229 drones overnight, of which 192 were destroyed or suppressed by 8am, and Zelensky put the toll from those strikes at four killed and 12 wounded, while local authorities cited by the Kyiv Independent reported at least 10 killed and 36 injured over the past day. "
"Russia's defence ministry said 153 Ukrainian drones were intercepted overnight, according to the Kyiv Post. Al Arabiya reported the Ukrainian strike as a response to Russian attacks over Christmas. Damage and casualties at the plant could not be independently verified.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["Kyiv Post","https://www.kyivpost.com/post/94046"],
["Al Arabiya","https://www.alarabiya.net/arab-and-world/2026/12/27/%D8%B1%D8%AF%D8%A7-%D8%B9%D9%84%D9%89-%D8%B6%D8%B1%D8%A8%D8%A7%D8%AA-%D8%B9%D9%8A%D8%AF-%D8%A7%D9%84%D9%85%D9%8A%D9%84%D8%A7%D8%AF-%D8%B2%D9%8A%D9%84%D9%8A%D9%86%D8%B3%D9%83%D9%8A-%D9%8A%D8%B3%D8%AA%D9%87%D8%AF%D9%81-%D8%AA%D8%B1%D8%B3%D8%A7%D9%86%D8%A9-%D8%B1%D9%88%D8%B3%D9%8A%D8%A7"],
["Kyiv Independent","https://kyivindependent.com/russian-attacks-kill-10-injure-36-across-ukraine-over-past-day-leaving-six-regions-partially-without-power/"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 206, section: "Ukraine", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 205,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 194,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
