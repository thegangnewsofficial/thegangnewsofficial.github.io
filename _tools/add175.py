import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import lngCarrierHero from './photos/lng-shamal-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport basraTankerHero from './photos/basra-tanker-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
assert anchor in a
entry=("    175: { src: basraTankerHero, alt: 'ناقلات نفط ترسو في ميناء البصرة النفطي في الخليج العربي', "
       "caption: 'ناقلات نفط في ميناء البصرة النفطي. صورة أرشيفية من البحرية الأميركية وليست من الحدث.', "
       "credit: 'U.S. Navy photo, public domain, via Wikimedia Commons' },\n")
a=a.replace(anchor, anchor+entry,1)
name=("هجمات مسيّرات على ثلاث ناقلات نفط قرب البصرة.. وروايتان حول استمرار التصدير")
detail=("استُهدفت ثلاث ناقلات نفط بمسيّرات في المياه الإقليمية العراقية قرب ميناء البصرة، الأربعاء 23 ديسمبر/كانون الأول، وفق ما أفادت به مصادر أمنية ومينائية وخلية الإعلام الأمني العراقية، في تصعيد لهجمات على الملاحة في المياه العراقية منذ بداية العام (رويترز). "
"وقال مسؤول أمني عراقي للجزيرة إن العراق لم يتمكن من تصدير النفط الأربعاء بسبب تصاعد الهجمات، بينما نقلت رويترز، عبر موقع داون، عن أربعة عاملين في الميناء وفي قطاع النفط أن عمليات التصدير عبر الموانئ الجنوبية مستمرة بشكل طبيعي. "
"ونقلت رويترز عن خلية الإعلام الأمني أن ناقلتين أُصيبتا، بإصابة طفيفة في إحداهما، دون خسائر بشرية، فيما قال مصدران أمني ومينائي إن ناقلة ثالثة تعرضت لضربة اندلع على إثرها حريق. "
"وأوردت الجزيرة أسماء الناقلات الثلاث استناداً إلى خلية الإعلام الأمني: «فلوريا» التي استُهدفت قرابة الساعة 1:45 بعد الظهر، و«إم تي وايلدبيست» عند الساعة الثالثة، و«ستيلا» التي استهدفتها مسيّرتان نحو الساعة 4:50 عصراً جنوب غرب ميناء النفط، وأشارت إلى أضرار مادية. "
"وقال مجلس محافظة البصرة إن لجنة التحقيق التي شكلها رئيس الوزراء علي الزيدي أكدت أن الهجمات لم تنطلق من داخل الأراضي العراقية، وإن الزيدي أمر بزيارة وفد إلى إيران لبحث «الأسباب والدوافع»، وشكل لجنة ثانية برئاسة مستشار الأمن القومي قاسم العبودي مُنحت 24 ساعة لتقديم نتائجها (الجزيرة؛ رويترز). "
"وجاءت الهجمات بعد مقتل عناصر من الحرس الثوري الإيراني في العراق، الاثنين، وهو حادث حمّلت طهران واشنطن مسؤوليته وأدانته بغداد بوصفه انتهاكاً للقانون الدولي، وقبل ذلك استُهدفت ناقلات في المياه العراقية في 15 و16 ديسمبر/كانون الأول (الجزيرة). ولم تعلن أي جهة مسؤوليتها عن هجمات الأربعاء.")
srcs=[["الجزيرة","https://www.aljazeera.com/news/2026/12/23/drone-attacks-target-three-oil-tankers-near-basra-iraq-halts-oil-exports"],
["رويترز (عرب نيوز)","https://www.arabnews.com/middle-east/three-oil-tankers-attacked-off-iraqs-basra-port-3017552"],
["داون (رويترز)","https://www.dawn.com/news/2053295/iraqs-southern-oil-exports-continue-despite-attacks-sources-say"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 175, section: "Middle East", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 174,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
# remove oldest story 163
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 163,')]
assert len(out)==len(lines)-1, len(lines)-len(out)
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
