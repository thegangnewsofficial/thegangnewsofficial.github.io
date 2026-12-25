import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import holyFamilyGazaHero from './photos/holy-family-gaza-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport keremShalomHero from './photos/kerem-shalom-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    189: { src: keremShalomHero, alt: 'شاحنة مساعدات تغادر معبر كرم أبو سالم بعد تفريغ حمولتها', "
       "caption: 'شاحنة مساعدات تغادر معبر كرم أبو سالم. صورة أرشيفية وليست من الحدث.', "
       "credit: 'الجيش الأميركي / الرقيب أول مالكولم كوهينز-آشلي / ويكيميديا كومنز، ملكية عامة' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="بيانات الجيش الإسرائيلي تظهر أن المساعدات إلى غزة بقيت دون الحد المتفق عليه في خطة ترمب"
detail=("كشفت بيانات داخلية للجيش الإسرائيلي اطلعت عليها صحيفة «الغارديان» أن إسرائيل أبقت شحنات المساعدات والمواد التجارية إلى غزة دون الحد الأدنى المتفق عليه في خطة الرئيس الأميركي دونالد ترمب المكونة من 20 نقطة، والتي تنص على السماح بدخول ما لا يقل عن 600 شاحنة يومياً، أو ما يعادل 4200 شاحنة أسبوعياً. وقالت الصحيفة إن البيانات، التي جُمعت لشركاء دوليين، لم تُسجل الوصول إلى هذا الهدف أو الاقتراب منه في أي أسبوع بين مايو/أيار ونهاية نوفمبر/تشرين الثاني، وإن الشحنات بقيت في معظم تلك الفترة دون ثلثي المستوى المطلوب. "
"ونقلت «الأناضول» عن تقرير «الغارديان» أن البيانات صادرة عن وحدة «كوغات» التابعة لوزارة الدفاع الإسرائيلية التي تشرف على دخول المساعدات، وأن التقرير أشار إلى إخلال إسرائيل ببندين آخرين في الخطة: استمرار الهجمات العسكرية، وتوسيع سيطرتها المباشرة إلى نحو 70% من القطاع مقابل خط انسحاب يغطي 53% من مساحته. وأضاف التقرير أن الهجمات أسفرت عن مقتل أكثر من 1700 فلسطيني في غزة منذ سريان وقف إطلاق النار، بينهم 387 طفلاً، وفق ما أوردته الصحيفة. "
"وقالت «ميدل إيست آي» إن الأرقام تخالف تصريحات رئيس الوزراء الإسرائيلي غادي آيزنكوت حول أحجام المساعدات، وإن الأمم المتحدة تحذر من أن البرد والفيضانات ونقص المأوى تقتل أطفالاً في غزة، بينما يدخل 1.7 مليون فلسطيني شتاءهم الرابع في خيام وملاجئ مؤقتة ومبانٍ متضررة، وفق «الأناضول». وتتهم إسرائيل حركة حماس بالإخلال بالاتفاق عبر رفض تسليم أسلحتها، فيما تنص الخطة على عملية نزع سلاح بإشراف مراقبين مستقلين مرتبطة بالانسحاب العسكري الإسرائيلي.")
assert '"' not in detail and '"' not in name
srcs=[["الغارديان","https://www.theguardian.com/world/ng-interactive/2026/dec/24/shelter-water-health-food-security-disaster-data-israel-aid-gaza"],
["الأناضول","https://aa.com.tr/en/middle-east/israel-misses-gaza-aid-target-despite-trump-plan-military-data-shows/4170949"],
["ميدل إيست آي","https://www.middleeasteye.net/news/israel-restricted-gaza-aid-months-breach-trump-ceasefire-deal-military-data-shows"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 189, section: "Middle East", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 188,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 177,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'keremShalomHero' in a)
