import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 209,' not in a
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    209: { src: taizArousHero, alt: 'صورة بانورامية لمدينة تعز اليمنية مع قلعة القاهرة على تلة صخرية', "
       "caption: 'مدينة تعز جنوب غربي اليمن. صورة أرشيفية ليست من المعارك الأخيرة.', "
       "credit: 'أنس الحاج / ويكيميديا كومنز، CC BY-SA 2.0' },\n")
assert anchor in a and 'import taizArousHero' in a
a=a.replace(anchor, anchor+entry,1)
name="معارك تعز: الحوثيون يعلنون السيطرة على مديريات والقوات الحكومية تقول إنها صدّت هجمات"
detail=("تتواصل المعارك على أطراف مدينة تعز جنوب غربي اليمن، بعدما أعلنت جماعة أنصار الله (الحوثيون) السيطرة على مركز مديرية مشرعة وحدنان ومعظم عزلها وقراها وأجزاء واسعة من مديرية صالة، بينما قالت القوات الحكومية إنها صدّت هجمات حوثية في منطقة ثعبات بالجبهة الشرقية وفي جبهتي مشرعة وحدنان بجبل صبر، بحسب الجزيرة نت. "
"وقال الجيش اليمني، الأحد، إنه رصد إطلاق 14 صاروخاً باليستياً وعدداً من المسيّرات باتجاه تعز، وأعلن في بيان تنفيذ 1023 عملية ضد الحوثيين في جبهات عدة بينها تعز ومأرب والجوف وحجة ولحج وشبوة والضالع، بحسب «عرب نيوز». "
"وأفاد مكتب شؤون الحصار في تعز بارتفاع حصيلة القصف والقنص إلى خمسة قتلى وتسعة مصابين من المدنيين، وفق «المهرية نت» والأناضول. "
"ونقلت وكالة شينخوا عن مسؤول عسكري محلي أن المعارك أسفرت عن مقتل نحو 25 مقاتلاً من الجانبين، وأن مئات الأسر نزحت من قرى جبل صبر إلى مدارس في المدينة. "
"وأعلنت منظمة الصحة العالمية أن محافظة تعز سجلت 76% من الضحايا الجدد في اليمن بين 15 و20 ديسمبر، بحسب «الأناضول».")
assert chr(34) not in detail and chr(34) not in name
srcs=[["الجزيرة نت","https://www.aljazeera.net/news/2026/12/27/%d8%a7%d9%86%d8%af%d9%81%d8%a7%d8%b9-%d8%ad%d9%88%d8%ab%d9%8a-%d9%86%d8%ad%d9%88-%d9%85%d8%af%d9%8a%d9%86%d8%a9-%d8%aa%d8%b9%d8%b2-%d9%85%d8%a7%d8%b0%d8%a7-%d9%8a%d8%b9%d9%86%d9%8a"],
["عرب نيوز","https://www.arabnews.com/middle-east/yemen-army-says-houthis-shelling-homes-displacing-civilians-in-taiz-as-fighting-continues-3017954"],
["شينخوا","https://english.news.cn/20261227/9480fa0c060041debf62c23375fe91eb/c.html"],
["الأناضول","https://aa.com.tr/en/middle-east/5-killed-9-injured-in-houthi-shelling-and-sniper-attacks-in-yemen-s-taiz-province/4172820"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 209, section: "اليمن", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 208,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 197,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
