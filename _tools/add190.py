import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import keremShalomHero from './photos/kerem-shalom-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport blueNileHero from './photos/blue-nile-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    190: { src: blueNileHero, alt: 'عاملون في حملة صحية ميدانية بولاية النيل الأزرق في السودان', "
       "caption: 'عاملون في حملة صحية ميدانية بولاية النيل الأزرق. صورة أرشيفية وليست من الحدث.', "
       "credit: 'ود عادل / ويكيميديا كومنز، رخصة CC BY-SA 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="نزوح أكثر من 378 ألف شخص في ولاية النيل الأزرق بالسودان منذ بداية العام"
detail=("قالت المنظمة الدولية للهجرة إن 378 ألفاً و439 شخصاً، يمثلون 76 ألفاً و155 أسرة، نزحوا داخل ولاية النيل الأزرق جنوب شرقي السودان بين 11 يناير/كانون الثاني و12 ديسمبر/كانون الأول 2026 بسبب تصاعد انعدام الأمن، بحسب «الأناضول». وأضافت المنظمة أن عدد النازحين في الولاية ارتفع بنسبة 51% مقارنة بـ251 ألفاً و385 شخصاً سُجلوا في 25 نوفمبر/تشرين الثاني، وأن 258 ألفاً و657 شخصاً نزحوا خلال الشهرين السابقين بين 15 أكتوبر/تشرين الأول و12 ديسمبر/كانون الأول. "
"ونقلت «أنباء الأمم المتحدة» عن ممثل منظمة الصحة العالمية في السودان عبد الناصر أبو بكر قوله إن حجم الاحتياجات الإنسانية «هائل» وإن مزيداً من الأسر تتواصل إلى مخيمات النزوح ومواقع الاستقبال، مشيرة إلى أن نحو 150 ألف شخص لجأوا إلى مخيم الدمازين في ستة أسابيع فقط، وأن 98% من النازحين سُجلوا في مواقع داخل الولاية والباقي في سبع ولايات أخرى بينها الجزيرة وسنار والخرطوم والقضارف. "
"ومنذ أبريل/نيسان 2023 تدور معارك بين الجيش السوداني وقوات الدعم السريع، أسفرت عن مقتل عشرات الآلاف ونزوح نحو 13 مليون شخص، بينهم 8.7 مليون نازح داخل السودان وأكثر من 4.7 مليون لاجئ في دول مجاورة، بحسب الأمم المتحدة التي ذكرت أن الطرفين كثّفا استخدام المسيّرات في الأشهر الأخيرة.")
assert '"' not in detail and '"' not in name
srcs=[["أنباء الأمم المتحدة","https://news.un.org/en/story/2026/12/1169061"],
["الأناضول","https://aa.com.tr/ar/%D8%A7%D9%84%D8%AF%D9%88%D9%84-%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9/%D8%A7%D9%84%D9%87%D8%AC%D8%B1%D8%A9-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A%D8%A9-%D9%86%D8%B2%D9%88%D8%AD-378-%D8%A3%D9%84%D9%81-%D8%B3%D9%88%D8%AF%D8%A7%D9%86%D9%8A-%D9%81%D9%8A-%D8%A7%D9%84%D9%86%D9%8A%D9%84-%D8%A7%D9%84%D8%A3%D8%B2%D8%B1%D9%82-%D9%85%D9%86%D8%B0-%D9%8A%D9%86%D8%A7%D9%8A%D8%B1/4168710"],
["ذا نيو عرب","https://www.newarab.com/news/more-378000-displaced-sudans-blue-nile-state-iom"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 190, section: "Africa", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 189,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 178,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'blueNileHero' in a)
