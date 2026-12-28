import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 215,' not in a
if 'taizJabalSabr' not in a:
    imp="import taizJabalSabr from './photos/taiz-jabal-sabr.jpg';\n"
    anchor_imp='import taizArousHero'
    i=a.index(anchor_imp); j=a.index('\n', i)+1
    a=a[:j]+imp+a[j:]
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    215: { src: taizJabalSabr, alt: 'منظر لمدينة تعز اليمنية من جبل صبر', "
       "caption: 'مدينة تعز من جبل صبر. صورة أرشيفية ليست من المعارك الأخيرة.', "
       "credit: 'Fuad Al-Qrize / ويكيميديا كومنز، CC BY 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="مقتل قائد المنطقة العسكرية الرابعة في معركة فك الحصار عن تعز مع استمرار المعارك والنزوح"
detail=("أعلنت الرئاسة اليمنية مقتل اللواء حمدي شكري، قائد المنطقة العسكرية الرابعة وقائد الفرقة الثانية بألوية العمالقة، وهو يقود معركة فك الحصار عن تعز، وقالت إن رئيس مجلس القيادة الرئاسي رشاد العليمي منحه وسام الشجاعة ورقّاه إلى رتبة فريق أول، بحسب وكالة الأنباء اليمنية سبأ والجزيرة نت. "
"وقالت مراسلة الجزيرة في تعز إن المعارك مستمرة على جبهات جبل صبر والمناطق الشرقية، وإن الطيران الحربي شن ست غارات على آليات وتجمعات للحوثيين، مع موجة نزوح من مناطق المواجهات باتجاه المدينة، وإن القوات الحكومية أعلنت كسر هجوم في جبهة مشرعة وحدنان ومقتل 246 من الحوثيين، وهو رقم نسبته إلى القوات الحكومية. "
"وذكرت اندبندنت عربية أن المعارك تتركز على الحدود بين تعز ولحج بمغطى جوي من التحالف العربي، وأن الحوثيين يستهدفون أحياء سكنية ومرفقا صحيا. "
"ووفق المنظمة الدولية للهجرة، نزح 471684 شخصا في اليمن بين الأول من يناير و26 ديسمبر، وكانت تعز أكبر مستقبل للنازحين بأكثر من 152 ألف شخص، بحسب الجزيرة نت. ولم يتسن التحقق من أرقام القتلى من مصدر مستقل.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["الجزيرة نت","https://www.aljazeera.net/news/2026/12/28/%d8%a7%d9%84%d8%b1%d8%a6%d8%a7%d8%b3%d8%a9-%d8%a7%d9%84%d9%8a%d9%85%d9%86%d9%8a%d8%a9-%d8%aa%d8%b9%d9%84%d9%86-%d9%85%d9%82%d8%aa%d9%84-%d9%82%d8%a7%d8%a6%d8%af"],
["وكالة سبأ","https://www.sabanew.net/story/ar/158502"],
["اندبندنت عربية","https://www.independentarabia.com/node/666178/%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9/%D9%85%D8%AA%D8%A7%D8%A8%D8%B9%D8%A7%D8%AA/%D8%A7%D8%AD%D8%AA%D8%AF%D8%A7%D9%85-%D8%A7%D9%84%D9%85%D8%B9%D8%A7%D8%B1%D9%83-%D9%81%D9%8A-%D8%AA%D8%B9%D8%B2-%D9%88%D9%84%D8%AD%D8%AC-%D9%88%D8%B3%D8%B7-%D9%85%D8%B3%D8%A7%D8%B9-%D9%84%D9%81%D9%83-%D8%A7%D9%84%D8%AD%D8%B5%D8%A7%D8%B1"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 215, section: "اليمن", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 214,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 203,')]
assert len(out)==len(lines)-1,(len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:13])
