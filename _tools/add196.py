import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 196,' not in a
imp="import guantanamoHero from './photos/guantanamo-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport sudanBorderHero from './photos/sudan-border-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    196: { src: sudanBorderHero, alt: 'صورة أرشيفية لمدينة الخرطوم', "
       "caption: 'صورة أرشيفية لمدينة الخرطوم وليست من الأحداث.', "
       "credit: 'Evon2023 / ويكيميديا كومنز، CC0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="الخرطوم تصف «العدوان الإثيوبي» بإعلان حرب وأديس أبابا تنفي"
detail=("قال وزير الخارجية السوداني محي الدين سالم إن «العدوان الإثيوبي على الأراضي السودانية باستخدام المليشيا الإرهابية إعلان حرب على السودان»، وذلك بعد أن أعلن الجيش السوداني، الجمعة، أنه صد هجوما واسعا لقوات الدعم السريع في ولاية القضارف شرقي البلاد، واتهم مقاتليها بعبور الحدود من الأراضي الإثيوبية. وقال سالم، في تصريحات لوكالة السودان للأنباء (سونا) عقب عودته من موسكو، إن الخرطوم أجرت اتصالات مكثفة مع وزراء خارجية وقادة منظمات دولية لإبلاغهم بتفاصيل ما وصفه بالعدوان، ودعا إلى تدخل دولي عاجل لمنع تصاعد أوسع، محذرا من أن أي محاولة لزعزعة أمن السودان «ستقابل برد حازم وحاسم». "
"وفي المقابل، رفضت إثيوبيا الاتهامات، وقالت إنها تتابع بقلق تصاعد القتال بين الجيش السوداني والدعم السريع على حدودها الغربية، وإنها ملتزمة بمنع استخدام أراضيها منطلقا لأي من طرفي النزاع، ودعت إلى وقف فوري لإطلاق النار وحل تفاوضي، بحسب الجزيرة. وكان رئيس الوزراء الإثيوبي آبي أحمد قد تعهد، الخميس، بمنع أي هجمات على السودان من الأراضي الإثيوبية، ورحبت الخرطوم بالعهد ثم اتهمت أديس أبابا بالسماح بهجوم بطائرة مسيرة على موقع في ولاية النيل الأزرق. "
"وأعلنت الخرطوم طلب اجتماعين طارئين لمجلس السلم والأمن الأفريقي ومجلس جامعة الدول العربية، في حين ذكرت الأناضول أن مجلس الأمن الدولي سيعقد اجتماعا طارئا الاثنين. ولم يتم التحقق من الاتهامات السودانية من مصدر مستقل. ويعود النزاع في السودان إلى أبريل 2023 بين الجيش بقيادة عبد الفتاح البرهان وقوات الدعم السريع بقيادة محمد حمدان دقلو، وأسفر عن مقتل عشرات الآلاف وتشريد الملايين.")
assert '"' not in detail and '"' not in name
srcs=[["الجزيرة نت","https://www.aljazeera.com/news/2026/12/26/declaration-of-war-whats-happening-along-the-sudan-ethiopia-border"],
["الأناضول","https://aa.com.tr/en/africa/sudan-says-alleged-ethiopian-aggression-through-rsf-is-declaration-of-war-/4171500"],
["ذي ناشونال","https://www.thenationalnews.com/news/mena/2026/12/26/tensions-between-ethiopia-and-sudans-military-backed-government-spike/"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 196, section: "Africa", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 195,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 184,')]
assert len(out)==len(lines)-1
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
