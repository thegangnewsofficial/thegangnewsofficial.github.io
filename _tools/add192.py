import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import hormuzHero from './photos/hormuz-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport hormuzStraitHero from './photos/hormuz-strait-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    192: { src: hormuzStraitHero, alt: 'صورة بالأقمار الاصطناعية لمضيق هرمز وشبه جزيرة مسندم', "
       "caption: 'صورة بالأقمار الاصطناعية لمضيق هرمز وشبه جزيرة مسندم. صورة أرشيفية وليست من الحادث.', "
       "credit: 'فريق موديس للاستجابة السريعة، مركز جودارد لرحلات الفضاء التابع لوكالة ناسا، ملكية عامة، عبر ويكيميديا كومنز' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="ناقلات تشتعل قرب مضيق هرمز.. إيران تتحدث عن ألغام بحرية وواشنطن تتهمها بالكذب"
detail=("قالت البحرية الإيرانية إن ناقلات نفط اصطدمت بألغام بحرية واشتعلت فيها النيران شرق مضيق هرمز وفي مياه شمال خليج عمان خلال اليومين الماضيين، واتهمت السفن بإيقاف أنظمة الملاحة ودخول مياه محظورة، بحسب وكالة الأناضول و«يورونيوز». "
"وذكرت «يورونيوز» نقلا عن الإعلام الإيراني أن حصيلة السفن التي اصطدمت بألغام واشتعلت بلغت 11 سفينة في يومين، فيما أفاد موقع «ميرين رادار» بأن البحرية الإيرانية تحدثت عن 12 سفينة، وقالت وكالة الأناضول إن البحرية أعلنت اشتعال ناقلتين مساء الجمعة دون أن تحدد هويتهما أو حجم الأضرار أو وجود ضحايا. "
"في المقابل، كتب وزير الخزانة الأميركي سكوت بيسنت أن «قيادة الحرس الثوري المنهارة تكذب عندما تزعم أن ناقلات النفط تصطدم بألغام في مضيق هرمز»، وقال إن المضيق مفتوح للجميع باستثناء الحرس، مشيرا إلى حصار بحري أميركي وعمليتين أسماهما «Economic Outcast» و«Epic Fury»، وفق موقع «ذا ديفنس بوست». "
"ونقلت «يورونيوز» عن إعلام قريب من الحرس الثوري أن شخصا على الأقل قُتل وأصيب أربعة آخرون في استهداف ناقلة قرب ساحل عمان. وقالت هيئة عمليات التجارة البحرية البريطانية، بحسب «ميرين رادار»، إنها تلقت بلاغا عن حادث بحري على بعد 19 ميلا بحريا شمال شرق خصَب في عمان لناقلة نفط كانت تحاول الخروج من المضيق، وإن الطاقم بخير ولم تُسجل أضرار بيئية.")
assert '"' not in detail and '"' not in name
srcs=[["الجزيرة نت","https://www.aljazeera.com/news/liveblog/2026/12/25/iran-war-live-us-says-iran-lying-about-tankers-hitting-mines-in-hormuz"],
["الأناضول","https://www.aa.com.tr/en/middle-east/iran-says-2-tankers-hit-mines-catch-fire-east-of-strait-of-hormuz/4171379"],
["The Defense Post","https://thedefensepost.com/2026/12/25/us-says-iran-is-lying-about-tankers-hitting-mines-in-strait-of-hormuz/"],
["يورونيوز","https://www.euronews.com/2026/12/24/iran-says-four-oil-tankers-hit-sea-mines-and-caught-fire-in-strait-of-hormuz"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 192, section: "Middle East", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 191,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 180,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'hormuzStraitHero' in a)
