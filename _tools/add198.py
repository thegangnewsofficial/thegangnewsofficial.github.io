import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 198,' not in a
imp="import buniaAerial from './photos/bunia-aerial.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport baghdadGreenZone from './photos/baghdad-green-zone.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    198: { src: baghdadGreenZone, alt: 'صورة أرشيفية لمنطقة الخضراء في بغداد', "
       "caption: 'صورة أرشيفية لمنطقة الخضراء في بغداد وليست من الأحداث.', "
       "credit: 'MohammadHuzam / ويكيميديا كومنز، CC BY-SA 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="بغداد ترفع الاستعداد الأمني بعد تحذير كتائب حزب الله لمحيط السفارة الأميركية"
detail=("أعلنت كتائب حزب الله العراقية، السبت، أن مسؤولها الأمني أبا مجاهد العساف دعا سكان محيط السفارة الأميركية في بغداد إلى الابتعاد مسافة 250 مترا على الأقل عن الموقع بدءا من السادسة مساء، واتهم رئيس الوزراء علي الزيدي بتجاوز «خطوط الدم» بعد حملة اعتقالات طالت قادة ومقاتلين في الجماعة، كما دعا عملاء مصرف «الجنوب الإسلامي» المرتبط بالزيدي إلى سحب أموالهم، وموظفي شركاته إلى الاستقالة خلال ثلاثة أيام، وفق ما نقلته الجزيرة وذي ناشونال. ولم يصدر حتى الآن بيان رسمي بشأن الاعتقالات. "
"وردا على ذلك، وجّه وزير الداخلية ياسر المالكي جميع الوحدات الأمنية بالانتشار في العاصمة بغداد وتشديد الإجراءات والتصدي بحزم لأي خرق للقانون أو محاولة للإخلال بالأمن والنظام العام «أيا كان الطرف أو الجماعة وراءه»، حسب بيان نقلته وكالة الأنباء العراقية، في حين ذكرت الجزيرة أن العراق رفع استعداد قواته القتالي إلى أعلى درجة. "
"وكانت الكتائب أعلنت، الجمعة، مسؤوليتها عن هجوم بطائرة مسيرة على قاعدة أميركية في الكويت، وقالت إنه رد على ضربة الاثنين أسفرت عن مقتل أربعة من الحرس الثوري الإيراني، وأعربت الكويت عن قلقها ودعت بغداد إلى منع استخدام أراضيها، حسب ذي ناشونال. ويأتي التصعيد بعد أن أمر الزيدي هذا الشهر بحل ألوية الكتائب الثلاثة داخل الحشد الشعبي، وبانسحاب مقاتليها من معقلهم في جرف الصخر وتسليم أسلحتهم، وأعلنت وسائل إعلام رسمية لاحقا أن القوات الحكومية تولت السيطرة على المنطقة سلميا.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["الجزيرة نت","https://www.aljazeera.com/news/2026/12/26/iraq-tightens-security-as-kataib-hezbollah-warns-people-to-avoid-us-embassy"],
["ذي ناشونال","https://www.thenationalnews.com/news/mena/2026/12/26/iran-backed-kataib-hezbollah-threatens-to-attack-us-embassy-in-baghdad-as-commanders-arrested/"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 198, section: "Iraq", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 197,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 186,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
