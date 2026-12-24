import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import egyptPovertyHero from './photos/egypt-poverty-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport dubaiBanksHero from './photos/dubai-banks-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    180: { src: dubaiBanksHero, alt: 'منظر جوي لأبراج دبي والطرق السريعة في وسط المدينة', "
       "caption: 'صورة أرشيفية لوسط دبي وليست من الحدث.', "
       "credit: 'pelican، CC BY-SA 2.0، عبر ويكيميديا كومنز' },\n")
a=a.replace(anchor, anchor+entry,1)
name="الإمارات دبي الوطني يستحوذ على حصة أغلبية في دبي الإسلامي بصفقة أسهم بقيمة 4.8 مليار دولار"
detail=("أعلنت مؤسسة دبي للاستثمار وبنك الإمارات دبي الوطني توقيع اتفاقية يشتري بموجبها البنك حصة المؤسسة كاملة في بنك دبي الإسلامي وعددها 2,024,955,636 سهماً عادياً، مقابل إصدار 469,035,597 سهماً جديداً لصالح المؤسسة، بحسب وكالة أنباء الإمارات. وبحسب الوكالة ترتفع حصة مؤسسة دبي للاستثمار في بنك الإمارات دبي الوطني من نحو 40.9% إلى 45%، ويرتفع رأس مال البنك المصدر من 6,316,598,253 سهماً إلى 6,785,633,850 سهماً. "
"وذكرت بلومبرغ أن قيمة الصفقة تبلغ نحو 4.8 مليار دولار، وأن أسهم بنك الإمارات دبي الوطني الجديدة كانت تساوي 17.5 مليار درهم بحسب إغلاق الأربعاء، في حين قُدّرت حصة دبي الإسلامي بنحو 20.4 مليار درهم، ما يترك لمؤسسة دبي للاستثمار حصة مباشرة في دبي الإسلامي. "
"وقالت «ذا ناشيونال» إن الصفقة تمنح بنك الإمارات دبي الوطني حصة أغلبية تبلغ 51.4% في دبي الإسلامي، وإنها مشروطة بإتمام استحواذ دبي الإسلامي على بنك الإمارات الإسلامي والحصول على موافقات تنظيمية وموافقة المساهمين، وهي خطوة تعمّق اندماج الحيازات المصرفية لحكومة دبي. "
"ولم تعلن الأطراف جدولاً زمنياً لإتمام الصفقة، ولم تصدر تعليقات على أثرها على أسعار الخدمات المصرفية أو على موظفي البنكين.")
srcs=[["وام","https://www.wam.ae/en/article/c3wagde-emirates-nbd-signs-purchase-agreement-acquire"],
["بلومبرغ","https://news.bloomberglaw.com/mergers-and-acquisitions/dubai-deepens-bank-shakeup-with-4-8-billion-emirates-nbd-deal"],
["ذا ناشيونال","https://www.thenationalnews.com/business/banking/2026/12/23/dubai-consolidates-banks-as-emirates-nbd-moves-to-take-majority-stake-in-dib/"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 180, section: "Business", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 179,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 168,')]
assert len(out)==len(lines)-1
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('tail ok:', 'على موظفي البنكين' in a)
