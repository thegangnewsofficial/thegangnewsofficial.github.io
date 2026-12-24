import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import malaysiaParliamentHero from './photos/malaysia-parliament-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport tripoliAirportHero from './photos/tripoli-airport-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    182: { src: tripoliAirportHero, alt: 'صالة مطار طرابلس الدولي وبرج المراقبة من بعيد', "
       "caption: 'صورة أرشيفية لمطار طرابلس الدولي وليست من الحدث.', "
       "credit: 'عبدالجواد الحسوني، CC BY-SA 3.0، عبر ويكيميديا كومنز' },\n")
a=a.replace(anchor, anchor+entry,1)
name="ليبيا تفتح محطة الركاب رقم 1 بمطار طرابلس الدولي بعد توقف قرابة 12 عامًا"
detail=("افتتح رئيس حكومة الوحدة الوطنية عبد الحميد الدبيبة، الخميس، محطة الركاب رقم 1 بمطار طرابلس الدولي، لتعود البوابة الجوية الرئيسية للعاصمة الليبية إلى الخدمة بعد توقف منذ يوليو 2014 بسبب أضرار لحقت بالمنشآت خلال الصراعات المسلحة، بحسب «الشرق الأوسط». "
"وقالت «الشرق الأوسط» إن أعمال الصيانة والتأهيل استغرقت أكثر من عامين وشملت رصف المهبط الرئيسي وتهيئة ساحات وقوف الطائرات وتحديث منظومات التفتيش الأمني وتسجيل المسافرين والأمتعة، فيما ذكرت الجزيرة نت أن الافتتاح يتزامن مع الذكرى الـ75 لاستقلال ليبيا في 24 ديسمبر 1951. "
"وقالت شركة الخطوط الجوية الليبية إنها ستبدأ تشغيل رحلاتها عبر المطار، الجمعة، برحلة من بنغازي إلى طرابلس ثم رحلة عودة، بحسب «الشرق الأوسط»، فيما ذكرت الجزيرة نت أن وزير الداخلية تعهد بمنع تكرار مظاهر الفوضى في المرفق الجوي. "
"ولم تُعلن الحكومة جدولًا كاملًا للرحلات الدولية أو موعدًا لفتح المحطات الأخرى، ولم تصدر تعليقات على أثر الافتتاح على أسعار التذاكر.")
srcs=[["الشرق الأوسط","https://aawsat.com/%D8%A7%D9%84%D8%B9%D8%A7%D9%84%D9%85-%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A/%D8%B4%D9%85%D8%A7%D9%84-%D8%A7%D9%81%D8%B1%D9%8A%D9%82%D9%8A%D8%A7/5356564-%D8%A7%D9%81%D8%AA%D8%AA%D8%A7%D8%AD-%D9%85%D8%B7%D8%A7%D8%B1-%D8%B7%D8%B1%D8%A7%D8%A8%D9%84%D8%B3-%D8%A7%D9%84%D8%AF%D9%88%D9%84%D9%8A-%D8%A8%D8%B9%D8%AF-%D8%AA%D9%88%D9%82%D9%81-12-%D8%B9%D8%A7%D9%85%D8%A7%D9%8B"],
["الجزيرة نت","https://www.aljazeera.net/news/2026/12/24/%d8%a8%d8%b9%d8%af-12-%d8%b9%d8%a7%d9%85%d8%a7-%d9%85%d8%b7%d8%a7%d8%b1-%d8%b7%d8%b1%d8%a7%d8%a8%d9%84%d8%b3-%d8%a7%d9%84%d8%af%d9%88%d9%84%d9%8a-%d9%8a%d8%b9%d9%88%d8%af"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 182, section: "Economy", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 181,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 170,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'tripoliAirportHero' in a)
