import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import taizArousHero from './photos/taiz-arous-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport gazaPortHero from './photos/gaza-port-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    185: { src: gazaPortHero, alt: 'برج ميناء غزة على الواجهة البحرية في مدينة غزة', "
       "caption: 'برج ميناء غزة في مدينة غزة. صورة أرشيفية وليست من الحدث.', "
       "credit: 'رامز حبوب / ويكيميديا كومنز، CC BY-SA 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="إسرائيل: قوة الاستقرار الدولية في غزة تبدأ عملها خلال ثلاثة أشهر ونزع سلاح حماس مهمتها الأولى"
detail=("قال وزير الخارجية الإسرائيلي يائير لابيد إن قوة الاستقرار الدولية في قطاع غزة، التي تشارك فيها المغرب، من المتوقع أن تبدأ عملها خلال ثلاثة أشهر، وإن مهمتها الأولى ستكون جمع سلاح حركة حماس، بحسب ما نقلته «المصري اليوم» عن حديثه إلى وفد من الصحفيين المغاربة يزور إسرائيل، وما نقلته وكالة شينخوا عن هيئة البث الإسرائيلية «كان». "
"وأضاف لابيد أن الجدول الزمني جرى الاتفاق عليه خلال لقاء الرئيس الأمريكي دونالد ترامب ورئيس الوزراء الإسرائيلي غادي آيزنكوت في منتجع مار-أ-لاغو بولاية فلوريدا، وأن ضباطاً غير مغاربة في القوة يتدربون حالياً داخل المغرب. "
"وقال إن كل ما تفعله إسرائيل في غزة مرهون بنزع سلاح حماس، وإنها لن تتحرك لصالح سكان القطاع ما دامت الحركة على حدودها. "
"وعلى الجانب الآخر، قال المستشار البارز في «مجلس السلام» جوش غرونباوم في مقابلة مع الجزيرة إن القوة الدولية يُتوقع أن تنتشر بحلول فبراير 2027، وإن إعادة الإعمار «تبدأ وتنتهي» بنزع سلاح حماس، وإن خطة المجلس لا تتعارض مع مهلة التسعين يوماً التي أعلنتها حكومة آيزنكوت، معتبراً أن لإسرائيل أن تتحرك كما ترى إذا فشل المسار الدبلوماسي. "
"وكان وزير الدفاع الإسرائيلي أفيغدور ليبرمان قد أمهل «مجلس السلام» ثلاثة أشهر لنزع سلاح حماس بشكل كامل ويمكن التحقق منه، محذراً من أن الجيش سيتولى المهمة دون قيود إن لم يتحقق ذلك، وفق وكالة «بميديا» الفلسطينية، التي نقلت عن المجلس أن إعادة إعمار غزة والانسحاب الإسرائيلي مرهونان بذلك، وأن حماس ستُحكم بأفعالها لا بأقوالها. "
"وكان مجلس الأمن الدولي قد أذن في نوفمبر 2025 بتشكيل القوة ضمن خطة سلام تنص أيضاً على انسحاب إسرائيلي وإعادة إعمار القطاع، وقال قائدها جاسبر جيفرز في أوائل ديسمبر إن أول 500 عنصر يُتوقع دخولهم إلى القطاع خلال 60 يوماً.")
assert '"' not in detail and '"' not in name
srcs=[["المصري اليوم","https://www.almasryalyoum.com/news/details/4447602"],
["شينخوا / CGTN","https://news.cgtn.com/news/2026-12-25/Gaza-intl-force-to-begin-operations-within-3-months-Israeli-FM-says-1T9C7GljSda/p.html"],
["الجزيرة","https://www.aljazeera.com/news/2026/12/23/international-force-to-deploy-to-gaza-by-february-board-of-peace-official"],
["بميديا","https://pmedia.ps/2026/12/25/israeli-defense-minister-grants-peace-council-three-months-to-disarm-hamas-in-gaza/?lang=en"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 185, section: "Middle East", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 184,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 173,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'gazaPortHero' in a)
m=re.search(r'number: 185,.*?detail: "(.*?)", sources:',a,re.S); print('detail len',len(m.group(1)))
