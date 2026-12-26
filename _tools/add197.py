import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 197,' not in a
imp="import sudanBorderHero from './photos/sudan-border-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport buniaAerial from './photos/bunia-aerial.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    197: { src: buniaAerial, alt: 'صورة أرشيفية جوية لمدينة بونيا في إقليم إيتوري', "
       "caption: 'صورة أرشيفية جوية لمدينة بونيا في إقليم إيتوري وليست من الأحداث.', "
       "credit: 'HokieRNB / ويكيميديا كومنز، ملكية عامة' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Ebola outbreak in DR Congo passes 7,000 deaths as fighting blocks the response"
detail=("The Democratic Republic of Congo's health ministry said on Saturday that 7,021 people had died out of 13,946 confirmed Ebola cases in the country's 17th and deadliest outbreak, up from 6,635 deaths and 13,278 cases on 15 December, according to figures reported by the Associated Press and Reuters. The ministry said 3,921 people have recovered. The outbreak was declared on 15 May in Ituri province and is caused by the Bundibugyo species of the virus, for which no vaccine or specific treatment has been approved, though trials are under way. "
"The share of infected people who die rose above 50 percent this month and exceeds 60 percent in parts of North Kivu province, including Beni, where most new infections are now recorded. Regional public health experts say a higher ratio points to shortcomings in surveillance, case detection and access to care, Al Jazeera reported. More than 60 percent of deaths nationwide happen outside Ebola treatment centres, according to data presented this month by the Africa Centres for Disease Control and Prevention. Reuters said an analysis of satellite imagery suggested the official toll may be substantially underestimated in two of the hardest-hit areas. "
"Containment efforts have been hampered by fighting in eastern Congo. More than 130 attacks on health facilities have been reported since May, and four of the eight affected provinces are engulfed in violence, the AP reported. World Health Organization Director-General Tedros Adhanom Ghebreyesus visited Bunia and other hotspots last weekend and called for humanitarian truces of at least six months so that health workers can reach affected communities safely, Xinhua reported. Four provinces, South Kivu, Nord-Ubangi, Sud-Ubangi and Bas-Uele, have gone 42 days without a new confirmed case, a step towards being declared free of Ebola. The outbreak is the second deadliest on record after the 2014-2016 West African epidemic, which infected more than 28,600 people and killed more than 11,000.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["Associated Press","https://apnews.com/article/congo-ebola-outbreak-d5c75fa14b524ec7af9db9d58806757c"],
["Al Jazeera","https://www.aljazeera.com/news/2026/12/26/ebola-death-toll-surpasses-7000-in-dr-congo"],
["France 24 (Reuters)","https://www.france24.com/en/africa/20261226-ebola-death-toll-tops-7-000-in-record-outbreak-government-data-shows"],
["Xinhua","https://english.news.cn/africa/20261226/932a492172bc4bc39c91efe87244d953/c.html"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 197, section: "Africa", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 196,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 185,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('imports ok:', 'buniaAerial' in a)
