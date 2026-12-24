import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import gerdHero from './photos/gerd-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport tradeHero from './photos/us-china-trade-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    178: { src: tradeHero, alt: 'حاويات وسفينة شحن في ميناء سياتل الأمريكي', "
       "caption: 'File photo of a container terminal in Seattle, USA.', "
       "credit: 'hobvias sudoneighm, CC BY 2.0, via Wikimedia Commons' },\n")
a=a.replace(anchor, anchor+entry,1)
name="US and China extend trade truce by six months to July 2027"
detail=("The United States and China have agreed to extend their trade truce by six months, US Treasury Secretary Scott Bessent and Trade Representative Jamieson Greer said on Wednesday. "
"In a joint statement the two officials said the pause, which had been due to expire on 10 January, will now run to 10 July 2027, and that the extension \"avoids unnecessary disruption to the economy, while we intensify our efforts to restore critical industries\". "
"China has not confirmed the extension. Al Jazeera reported that the Chinese embassy in Washington did not immediately respond to a request for comment, and that President Trump and President Xi Jinping had left last week's G20 summit in Florida without an agreement on extending the pause. "
"The announcement comes as Trump weighs whether to approve a sweeping bipartisan law tightening restrictions on advanced American semiconductor exports, a proposal Beijing has criticised, the BBC reported. Bessent wrote on X that Washington's relationship with Beijing was \"the strongest it has ever been\" after four meetings with Xi, and Trump said at an agricultural event in Florida that the extension would help \"avoid further escalation\". "
"According to Al Jazeera, the two sides agreed a one-year truce in October 2025 on the sidelines of the APEC summit in South Korea, following a 90-day pause announced that May. The BBC reported that Beijing had previously agreed to buy more US agricultural products as part of the truce, and Trump said China would \"buy now more than they've ever bought before\". "
"Neither side announced new tariff levels, a schedule for further talks, or details of how the chip legislation would affect the truce.")
srcs=[["BBC News","https://www.bbc.com/news/articles/cwr55m6j35r9o"],
["Al Jazeera","https://www.aljazeera.com/economy/2026/12/24/us-and-china-extend-trade-truce-by-6-months-trump-administration-says"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 178, section: "Business", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 177,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 166,')]
assert len(out)==len(lines)-1
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('detail ok:', 'chip legislation would affect the truce' in a)
