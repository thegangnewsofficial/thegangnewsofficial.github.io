import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 194,' not in a, 'already added'
imp="import christchurchHero from './photos/christchurch-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport lakeChadShore from './photos/lake-chad-shore.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    194: { src: lakeChadShore, alt: 'شاطئ بحيرة تشاد', "
       "caption: 'شاطئ بحيرة تشاد. صورة أرشيفية وليست من الهجوم.', "
       "credit: 'Coolthoom1 / ويكيميديا كومنز، رخصة CC BY-SA 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="مقتل 56 جنديا تشاديا في كمين لبوكو حرام بمقاطعة البحيرة.. وروايات متضاربة حول الحصيلة"
detail=("قتل 56 جنديا تشاديا وأصيب 145 آخرون في هجوم شنه مقاتلون من بوكو حرام على دورية للجيش في منطقة ليغوي 3 بمقاطعة البحيرة قرب الحدود مع النيجر، بحسب بيان للجيش التشادي قرأه المتحدث باسمه الجنرال شانان إيساخا الشيخ على التلفزيون الرسمي مساء الجمعة. وقال الشيخ إن أكثر من 200 من المهاجمين قتلوا بينهم أربعة من قياداتهم، وإن الاشتباك استمر نحو خمس ساعات قبل أن ينسحب المهاجمون، وإن عمليات التمشيط ما زالت مستمرة مع الإعلان لاحقا عن حصيلة نهائية. "
"وقال مسؤول عسكري لوكالة الصحافة الفرنسية طالبا عدم كشف هويته إن الجيش دفن 24 من جنوده على الأقل وأحصى 114 جريحا وفقد كثيرا من الأسلحة الفردية، في حين أعطت مصادر أخرى للوكالة أرقاما تتراوح بين عدد من الجنود وعشرات، وأشارت لو موند إلى أن قائد القطاع الثاني في القوة المشتركة متعددة الجنسيات كان بين الجرحى. "
"وأوردت شينخوا أن الحصيلة الإجمالية تجاوزت 250 قتيلا بينهم 56 جنديا وأكثر من 200 مقاتل، نقلا عن بيان الجيش، وأشارت إلى تقارير محلية بمقتل ضباط كبار. ولم يتسن التحقق من أرقام الجيش من مصدر مستقل، ولم يصدر تأكيد مستقل لهوية المهاجمين، غير أن الجيش نسب الهجوم إلى بوكو حرام. "
"وندد الرئيس الفرنسي إيمانويل ماكرون بالهجوم في منشور على منصة إكس وقال إن الإرهاب يضرب تشاد مجددا، وأعرب عن تضامن بلاده مع أهالي الضحايا والمصابين، بحسب الجزيرة نت. ويعد حوض بحيرة تشاد، الممتد بين تشاد والنيجر ونيجيريا والكاميرون، معقلا رئيسيا لبوكو حرام وتنظيم الدولة الإسلامية في غرب أفريقيا، وسجلت الأشهر الأخيرة تصاعدا في هجمات فصيل يعرف بجماعة أهل السنة للدعوة والجهاد شملت عمليات خطف وهجمات على مواقع عسكرية.")
assert '"' not in detail and '"' not in name
srcs=[["الجزيرة نت","https://www.aljazeera.net/news/2026/12/26/%d9%85%d9%82%d8%aa%d9%84-24-%d8%ac%d9%86%d8%af%d9%8a%d8%a7-%d8%aa%d8%b4%d8%a7%d8%af%d9%8a%d8%a7-%d9%88%d8%a5%d8%b5%d8%a7%d8%a8%d8%a9-114-%d9%81%d9%8a-%d9%87%d8%ac%d9%88%d9%85"],
["لو موند / وكالة الصحافة الفرنسية","https://www.lemonde.fr/afrique/article/2026/12/26/tchad-plusieurs-militaires-tues-lors-d-une-attaque-de-boko-haram-emmanuel-macron-denonce-un-nouvel-acte-de-terrorisme_6825361_3212.html"],
["شينخوا","https://english.news.cn/20261226/fe9d429558144eb5a103142b701d477c/c.html"],
["ذا ديفينس بوست","https://thedefensepost.com/2026/12/25/chad-says-56-soldiers-killed-in-boko-haram-attack-near-niger-border/"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 194, section: "Africa", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 193,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 182,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'lakeChadShore' in a)
