import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 202,' not in a
imp="import hormuzHero from './photos/hormuz-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport quneitraHermon from './photos/quneitra-hermon.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    202: { src: quneitraHermon, alt: 'منظر ثلجي في منطقة جبل الشيخ قرب قلعة الجندل جنوبي سوريا', "
       "caption: 'منظر ثلجي في منطقة جبل الشيخ قرب قلعة الجندل. صورة أرشيفية وليست من الأحداث.', "
       "credit: 'Nunusandio / Wikimedia Commons, CC BY-SA 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="تصعيد إسرائيلي في جنوب سوريا: قصف مدفعي وتوغلات ودمشق تعدها خرقا لاتفاق 1974"
detail=("شهد جنوب سوريا، الأحد، قصفا مدفعيا إسرائيليا وإطلاق نار كثيف مع تحليق طائرات حربية ومسيّرات، وقال التلفزيون السوري إن قوات إسرائيلية متمركزة في تل الأحمر الغربي قصفت بالمدفعية محيط تل الأحمر الشرقي وقرية الأصبح وألقت قنابل مضيئة فوق بلدة كودنة بريف القنيطرة الأوسط، وإن قوات أطلقت النار بكثافة من ثكنة الجزيرة في قرية معرية بريف درعا الغربي، بحسب الجزيرة والعربية. وأعلن الجيش الإسرائيلي سماع إطلاق نار قرب موقع عسكري له في جنوب سوريا، وقال إن قواته تنفذ عمليات تمشيط وإن التفاصيل قيد الفحص، ثم أعلن مقتل مسلح أطلق النار باتجاه الموقع. "
"وجاء ذلك بعد يوم من توغل قوات إسرائيلية بسيارتين في وادي الرقاد بريف درعا الغربي، وإقامتها حاجزا مؤقتا لتفتيش المارة بين قريتي العجرف وأم باطنة بريف القنيطرة، وفق ما أورده مركز سجل ومنصة سوريا الآن نقلا عن مصادر محلية، بحسب الجزيرة. وأفادت الإخبارية السورية بأن دبابة ميركافا توغلت في الأطراف الغربية لبلدة جباتا الخشب ودهست أكثر من 100 شجرة مثمرة قبل أن تنسحب، وأن قوات إسرائيلية احتجزت ثلاثة شبان سوريين خلال توغل في ريف القنيطرة الشمالي قبل الإفراج عنهم صباح السبت. "
"وتعد دمشق هذه التوغلات خرقا لاتفاق فض الاشتباك الموقع عام 1974، وتطالب بخروج القوات الإسرائيلية من أراضيها وتدعو المجتمع الدولي إلى ردع هذه الممارسات، بحسب العربية. ولم تعلن السلطات السورية إحصاءات عن ضحايا القصف، ولم يتسن التحقق من التفاصيل الميدانية من مصدر مستقل.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["الجزيرة نت","https://www.aljazeera.net/news/2026/12/27/%d8%aa%d8%b5%d8%b9%d9%8a%d8%af-%d8%a5%d8%b3%d8%b1%d8%a7%d8%a6%d9%8a%d9%84%d9%8a-%d9%81%d9%8a-%d8%ac%d9%86%d9%88%d8%a8-%d8%b3%d9%88%d8%b1%d9%8a%d8%a7-%d9%88%d9%82%d8%b5%d9%81"],
["العربية","https://www.alarabiya.net/arab-and-world/syria/2026/12/27/%D8%A7%D9%84%D8%AA%D9%84%D9%81%D8%B2%D9%8A%D9%88%D9%86-%D8%A7%D9%84%D8%B3%D9%88%D8%B1%D9%8A-%D9%82%D8%B5%D9%81-%D9%85%D8%AF%D9%81%D8%B9%D9%8A-%D8%A7%D8%B3%D8%B1%D8%A7%D8%A6%D9%8A%D9%84%D9%8A-%D9%88%D9%82%D9%86%D8%A7%D8%A8%D9%84-%D9%85%D8%B6%D9%8A%D8%A6%D8%A9-%D9%81%D9%8A-%D8%B1%D9%8A%D9%81-%D8%A7%D9%84%D9%82%D9%86%D9%8A%D8%B7%D8%B1%D8%A9"],
["الجزيرة نت (26 ديسمبر)","https://www.aljazeera.net/news/2026/12/26/%d8%a7%d9%84%d8%a7%d8%ad%d8%aa%d9%84%d8%a7%d9%84-%d9%8a%d9%86%d8%b5%d8%a8-%d8%ad%d8%a7%d8%ac%d8%b2%d8%a7-%d9%81%d9%8a-%d8%b1%d9%8a%d9%81-%d8%a7%d9%84%d9%82%d9%86%d9%8a%d8%b7%d8%b1%d8%a9"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 202, section: "Syria", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 201,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 190,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
