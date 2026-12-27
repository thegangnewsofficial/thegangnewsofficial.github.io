import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 204,' not in a
imp="import haretHreik from './photos/haret-hreik.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport baghdadTigris from './photos/baghdad-tigris.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    204: { src: baghdadTigris, alt: 'منظر جوي لنهر دجلة وهو يشق مدينة بغداد', "
       "caption: 'منظر جوي لنهر دجلة في بغداد. صورة أرشيفية وليست من الأحداث.', "
       "credit: 'DoD photo by Dominique A. Pineiro / Wikimedia Commons, Public domain' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="بغداد ترفع الاستنفار والكتائب تتريث.. والسيستاني يدعو لخفض التصعيد"
detail=("أعلنت غرفة عمليات كتائب حزب الله، فجر الأحد، أنها أمرت مقاتليها بالتريث في مباشرة العمل «لحين صدور أوامر جديدة» من أمينها العام أبو حسين الحميداني، بعد يوم من تهديدات أطلقها مسؤولها الأمني أبو مجاهد العساف باستهداف السفارة الأميركية في بغداد ومصالح رئيس الوزراء علي الزيدي ودولة الإمارات، واتهامه الزيدي بتجاوز «خطوط الدم» باعتقال عناصر من الفصيل، بحسب رووداو والعربية. "
"وأمرت السلطات العراقية برفع درجة التأهب القتالي والأمني إلى أعلى مستوياته ونشر القوات في شوارع بغداد مع حركة طيران فوق العاصمة، وتوعد جهاز مكافحة الإرهاب بضرب «بيد من حديد» كل من يهدد أمن البلاد واستقرارها، بحسب رووداو. ونقل مراسل العربية عن مصادر أن المرجع الشيعي علي السيستاني حث الحكومة والكتائب على وقف التصعيد، وإن تدخل مرجعية النجف نزع فتيل الأزمة دون أن ينهي التوتر بين الطرفين. "
"وفي طهران، أبلغ وزير الخارجية الإيراني عباس عراقجي نظيره العراقي فؤاد حسين، في اتصال هاتفي السبت، استعداد إيران لمساعدة الأطراف العراقية على الحوار والمصالحة، مؤكدا أن الخلافات الداخلية العراقية يجب أن تحل بالحوار السلمي، بحسب شفق نيوز. ويأتي التصعيد بعد أن أمر الزيدي بحل ألوية كتائب حزب الله داخل الحشد الشعبي وانسحاب مقاتليها من معقلهم في جرف الصخر وتسليم أسلحتهم، وبعد إعلان الكتائب مسؤوليتها عن هجوم بطائرة مسيرة على قاعدة أميركية في الكويت قالت إنه رد على ضربة أسفرت عن مقتل أربعة من الحرس الثوري الإيراني، بحسب العربية. ولم يتسن التحقق من تفاصيل الاتهامات المتبادلة من مصدر مستقل.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["العربية","https://www.alarabiya.net/arab-and-world/iraq/2026/12/27/%D8%A8%D8%BA%D8%AF%D8%A7%D8%AF-%D8%AA%D8%B3%D8%AA%D9%86%D9%81%D8%B1-%D9%88%D8%A7%D9%84%D8%B3%D9%8A%D8%B3%D8%AA%D8%A7%D9%86%D9%8A-%D9%8A%D8%AF%D8%B9%D9%88-%D9%84%D9%84%D8%AA%D9%87%D8%AF%D8%A6%D8%A9-%D9%88%D9%83%D8%AA%D8%A7%D8%A6%D8%A8-%D8%AD%D8%B2%D8%A8-%D8%A7%D9%84%D9%84%D9%87-%D8%AA%D8%AA%D8%B1%D9%8A%D8%AB"],
["رووداو","https://www.rudaw.net/english/categories/iraq/1080790/kata-ib-hezbollah-tells-fighters-to-hold-off-operations-amid-tensions-with-baghdad"],
["شفق نيوز","https://www.shafaq.com/en/Iraq/Iran-offers-to-mediate-amid-escalating-tensions-in-Iraq"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 204, section: "Iraq", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 203,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 192,')]
assert len(out)==len(lines)-1,(len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
