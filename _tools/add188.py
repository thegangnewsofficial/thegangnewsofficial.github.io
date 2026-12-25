import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import abiyAhmedHero from './photos/abiy-ahmed-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport holyFamilyGazaHero from './photos/holy-family-gaza-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    188: { src: holyFamilyGazaHero, alt: 'واجهة كنيسة العائلة المقدسة الكاثوليكية في مدينة غزة', "
       "caption: 'كنيسة العائلة المقدسة الكاثوليكية في مدينة غزة. صورة أرشيفية وليست من الحدث.', "
       "credit: 'دان بالراز / ويكيميديا كومنز، رخصة CC BY-SA 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="غارات إسرائيلية قرب كنيسة العائلة المقدسة في غزة عشية عيد الميلاد"
detail=("شنّ الجيش الإسرائيلي غارات جوية على مدينة غزة عشية عيد الميلاد، استهدفت مبنى سكنياً ملاصقاً لكنيسة العائلة المقدسة الكاثوليكية في حي الزيتون، وهي الكنيسة الكاثوليكية الوحيدة في القطاع، بينما كان المصلون يخرجون من قداس العيد، بحسب وكالة أسوشيتد برس التي ذكرت أن صوت الغارة دفع أطفالاً إلى العودة مسرعين إلى داخل الكنيسة. "
"وقالت «الجزيرة نت» إن الجيش الإسرائيلي أصدر أمراً بإخلاء المربع السكني مساء الخميس قبل الغارات، وإن وسائل إعلام فلسطينية أفادت بتدمير عمارة أبو شعبان بالكامل واندلاع حريق في نقطة قريبة لبيع الوقود، وغارات أخرى قرب مؤسسة كاريتاس القدس وشارع الوحدة ومنطقة الساحة وسط المدينة. "
"ونقل موقع «WION» عن أسوشيتد برس أن غارة ثانية وقعت قرب مؤسسة كاريتاس، فيما أشارت «الجزيرة نت» إلى أن المشاهد أثارت إدانات واسعة على منصات التواصل، وأن مسيحيي غزة يحيون عيد الميلاد الرابع وسط الحرب، وأن الكنيسة تستضيف عائلات نازحة.")
assert '"' not in detail and '"' not in name
srcs=[["الجزيرة نت","https://www.aljazeera.net/news/2026/12/25/%d8%a5%d8%b1%d9%87%d8%a7%d8%a8-%d9%84%d8%a7-%d9%8a%d8%b9%d8%b1%d9%81-%d8%a7%d9%84%d8%a3%d8%b9%d9%8a%d8%a7%d8%af-%d9%82%d8%b5%d9%81-%d8%a5%d8%b3%d8%b1%d8%a7%d8%a6%d9%8a%d9%84%d9%8a"],
["WION نقلاً عن أسوشيتد برس","https://www.wionews.com/world/israel-strikes-gaza-near-holy-family-church-christmas-eve-1798175141434"],
["Vatican Report","https://www.vaticanreport.com/articolo/gaza-israeli-strike-near-holy-family-church-on-christmas-eve-ap-reports-5778?lang=en"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 188, section: "Middle East", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 187,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 176,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'holyFamilyGazaHero' in a)
