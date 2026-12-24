import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import tradeHero from './photos/us-china-trade-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport egyptPovertyHero from './photos/egypt-poverty-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    179: { src: egyptPovertyHero, alt: 'منظر ليلي لوسط القاهرة وكوبري جامعة الدول العربية على النيل', "
       "caption: 'صورة أرشيفية لوسط القاهرة. وليست من الحدث.', "
       "credit: 'Wael El Sisi، CC BY-SA 3.0، عبر ويكيميديا كومنز' },\n")
a=a.replace(anchor, anchor+entry,1)
name="معدل الفقر في مصر يقفز إلى 36.6% في أول مسح منذ 2020"
detail=("أعلن الجهاز المركزي للتعبئة العامة والإحصاء في مصر أن معدل الفقر المادي ارتفع إلى 36.6% في بحث الدخل والإنفاق والاستهلاك لعام 2023/2024، مقابل 33.5% في البحث السابق 2021/2022، أي بزيادة 3.1 نقطة مئوية، بحسب الجزيرة نت والمصري اليوم. وقالت الجزيرة نت إن هذا يعني أن أكثر من واحد من كل ثلاثة مصريين يُصنف فقيراً وفق تصنيف الجهاز، وإن التضخم القياسي وأسعار الوقود والغذاء تسببت في تآكل القوة الشرائية للأسر. "
"ونقلت رويترز عن نتائج المسح، الذي أُجري بين أكتوبر 2023 وسبتمبر 2024، أن التضخم بلغ ذروته عند 40.3% في سبتمبر 2023، وأن الإنفاق على الغذاء والمشروبات استحوذ على 40.2% من إنفاق الأسر مقابل 31.1% في 2019/2020. وأشارت الجزيرة نت إلى أن الحكومة كانت تتوقع وصول معدل الفقر إلى 46.9% لولا الدعم بجميع أشكاله، في حين ذكر المصري اليوم أن الدعم أسهم في خفض المعدل بنحو 10.3 نقطة مئوية، وأن متوسط الدخل الشهري للأسرة بلغ نحو 11.3 ألف جنيه. "
"وقال موقع «المنصة» إن النسبة تمثل أعلى مستوى مسجل، وإن إعلانها جاء بعد تأخر في نشر نتائج مسح 2021/2022، الذي اكتفى الجهاز بنشر بياناته على مراحل من دون تقرير شامل. "
"وتأتي النتائج قبل أيام من إعلان الحكومة خطة اقتصادية بعد انتهاء برنامج صندوق النقد الدولي، بحسب رويترز، ولم تُعلن الحكومة حتى الآن إجراءات محددة للتعامل مع الأرقام الجديدة، كما لم يصدر تعليق رسمي على مقارنة النسبتين.")
srcs=[["الجزيرة نت","https://www.aljazeera.net/ebusiness/2026/12/22/%d9%81%d9%8a-%d8%a3%d9%88%d9%84-%d9%85%d8%b3%d8%ad-%d9%85%d9%86%d8%b0-2020-%d9%85%d8%b9%d8%af%d9%84-%d8%a7%d9%84%d9%81%d9%82%d8%b1-%d9%81%d9%8a-%d9%85%d8%b5%d8%b1-%d9%8a%d9%82%d9%81%d8%b2"],
["المصري اليوم","https://www.almasryalyoum.com/news/details/4446489"],
["رويترز (عبر أفريكا نيوز)","https://www.africanews.com/2026/12/23/egypts-poverty-rate-rises-to-366-driven-by-high-inflation-survey/"],
["المنصة","https://almanassa.com/en/news/35661"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 179, section: "Economy", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 178,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 167,')]
assert len(out)==len(lines)-1
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('detail tail ok:', 'لم يصدر تعليق رسمي' in a)
