import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import kaliningradCathedralHero from './photos/kaliningrad-cathedral-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport abiyAhmedHero from './photos/abiy-ahmed-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    187: { src: abiyAhmedHero, alt: 'صورة للرئيس الإثيوبي آبي أحمد في مناسبة رسمية', "
       "caption: 'رئيس الوزراء الإثيوبي آبي أحمد. صورة أرشيفية وليست من الحدث.', "
       "credit: 'بعثة الاتحاد الأفريقي في الصومال / ويكيميديا كومنز، رخصة CC0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="تصعيد على الحدود السودانية الإثيوبية: الجيش يعلن صدّ تسلل للدعم السريع والخرطوم تطلب جلسة عاجلة لمجلس الأمن"
detail=("أعلن الجيش السوداني، الجمعة، أن قواته صدّت مجموعات من قوات الدعم السريع تسللت من داخل الأراضي الإثيوبية عبر منطقتي تايا ومعبر القلابات في ولاية القضارف، وأنها دمّرت عربات قتالية وأجبرتها على الفرار، ووصف بيان القيادة العامة الهجوم بأنه «انتهاك خطير» للحدود وتهديد للأمن والاستقرار، بحسب «RT عربي» و«العربية»، التي أفادت أيضاً بأن الدعم السريع شنّ هجمات بالمسيّرات على الدمازين والروصيرص في إقليم النيل الأزرق. "
"وقالت مصادر عسكرية للجزيرة نت إن مسيّرتين قادمتين من إثيوبيا استهدفتا هذا الأسبوع منطقتي باسندة ودوكة الحدوديتين وأسفرتا عن مقتل ثلاثة مدنيين وثلاثة عسكريين، وأعلنت الحكومة السودانية إغلاق معبر القلابات، ووجّهت رسالة إلى رئيس مجلس الأمن طلبت فيها عقد اجتماع عاجل واتهمت أديس أبابا بدعم الدعم السريع عسكرياً ولوجستياً. "
"وفي المقابل، قال رئيس الوزراء الإثيوبي آبي أحمد إنه طلب من عناصر الدعم السريع الابتعاد عن الحدود، وتعهّد بأنه لن تُشن أي هجمات على السودان من الأراضي الإثيوبية، بحسب «TRT عربي» و«اندبندنت عربية»، التي ذكرت أن الخرطوم رحّبت بالتعهد لكنها تنتظر تنفيذه.")
assert '"' not in detail and '"' not in name
srcs=[["الجزيرة نت","https://www.aljazeera.net/news/2026/12/24/%d8%a7%d9%84%d8%b3%d9%88%d8%af%d8%a7%d9%86-%d9%8a%d8%af%d9%8a%d9%86-%d9%87%d8%ac%d9%85%d8%a7%d8%aa-%d8%a8%d9%85%d8%b3%d9%8a%d8%b1%d8%a7%d8%aa-%d9%85%d9%86"],
["العربية","https://www.alarabiya.net/arab-and-world/sudan/2026/12/25/%D8%A7%D9%84%D8%AC%D9%8A%D8%B4-%D8%A7%D9%84%D8%B3%D9%88%D8%AF%D8%A7%D9%86%D9%8A-%D9%82%D9%88%D8%A7%D8%AA%D9%86%D8%A7-%D8%AA%D8%B9%D8%A7%D9%85%D9%84%D8%AA-%D9%85%D8%B9-%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A7%D8%AA-%D8%AA%D8%A7%D8%A8%D8%B9%D8%A9-%D9%84%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%B3%D8%B1%D9%8A%D8%B9-%D8%B9%D8%A8%D8%B1%D8%AA-%D8%A7%D9%84%D8%AD%D8%AF%D9%88%D8%AF-%D9%85%D9%86-%D8%A7%D8%AB%D9%8A%D9%88%D8%A8%D9%8A%D8%A7-"],
["RT عربي","https://rtarabic.com/middle_east/1867564-%D8%A7%D9%84%D8%AC%D9%8A%D8%B4-%D8%A7%D9%84%D8%B3%D9%88%D8%AF%D8%A7%D9%86%D9%8A-%D9%8A%D8%B9%D9%84%D9%86-%D8%A5%D8%AD%D8%A8%D8%A7%D8%B7-%D8%AA%D8%B3%D9%84%D9%84-%D9%84%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%B3%D8%B1%D9%8A%D8%B9-%D8%B9%D8%A8%D8%B1-%D8%AD%D8%AF%D9%88%D8%AF-%D8%A5%D8%AB%D9%8A%D9%88%D8%A8%D9%8A%D8%A7-%D9%88%D9%8A%D9%83%D8%B4%D9%81-%D8%AA%D9%81%D8%A7%D8%B5%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D8%B9%D8%A7%D8%B1%D9%83/"],
["اندبندنت عربية","https://www.independentarabia.com/node/665964/%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9/%D9%85%D8%AA%D8%A7%D8%A8%D8%B9%D8%A7%D8%AA/%D8%A7%D9%84%D9%85%D8%B3%D9%8A%D8%B1%D8%A7%D8%AA-%D8%A7%D9%84%D8%B9%D8%A7%D8%A8%D8%B1%D8%A9-%D9%84%D9%84%D8%AD%D8%AF%D9%88%D8%AF-%D8%A7%D9%84%D8%B4%D8%B1%D9%82%D9%8A%D8%A9-%D8%AA%D8%B4%D8%B9%D9%84-%D8%A7%D9%84%D9%85%D9%88%D8%A7%D8%AC%D9%87%D8%A9-%D8%A8%D9%8A%D9%86-%D8%A7%D9%84%D8%B3%D9%88%D8%AF%D8%A7%D9%86-%D9%88%D8%A5%D8%AB%D9%8A%D9%88%D8%A8%D9%8A%D8%A7"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 187, section: "Africa", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 186,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 175,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'abiyAhmedHero' in a)
