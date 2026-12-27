import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 203,' not in a
imp="import quneitraHermon from './photos/quneitra-hermon.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport haretHreik from './photos/haret-hreik.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    203: { src: haretHreik, alt: 'مبان سكنية في منطقة حارة حريك بالضاحية الجنوبية لبيروت', "
       "caption: 'مبان في منطقة حارة حريك بالضاحية الجنوبية لبيروت. صورة أرشيفية وليست من الأحداث.', "
       "credit: 'Bertramz / Wikimedia Commons, CC BY-SA 3.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="حزب الله يؤكد مقتل رئيس أركانه بلال أبو عيسى في غارة إسرائيلية جنوب بيروت"
detail=("أعلن حزب الله، فجر الأحد، مقتل رئيس أركانه بلال أبو عيسى، واسمه الحقيقي محمد علي شرف، في غارة إسرائيلية استهدفت شقة في منطقة دوحة الحص بمحافظة جبل لبنان جنوب بيروت، وقال إن التشييع يقام بعد ظهر الأحد في الضاحية الجنوبية، بحسب العربية والشرق الأوسط. "
"وكان الجيش الإسرائيلي أعلن مساء السبت أنه استهدف أبا عيسى «في مخبأ بمنطقة جبل لبنان لإزالة تهديد فوري»، ونقلت رويترز عن مسؤول عسكري إسرائيلي قوله إن الحزب حاول مرارا خلال الأشهر الماضية إعادة بناء قدراته العسكرية وإن أبا عيسى كان «المحرك» وراء تلك المحاولات وإن أنشطته تشكل تهديدا مباشرا للمدنيين الإسرائيليين، بحسب الجزيرة نت. "
"والغارة هي الأولى على قيادي كبير في الحزب منذ تولي غادي آيزنكوت رئاسة الحكومة الإسرائيلية في 10 ديسمبر، والأقرب إلى بيروت منذ أشهر، بحسب الجزيرة نت. ونقلت صحيفة إسرائيل هايوم أن القيادة السياسية الإسرائيلية أقرت العملية وإن الولايات المتحدة أُبلغت بها، وقال الجيش إنه في حالة تأهب لاحتمال رد، وفق الجزيرة نت. وذكرت العربية أن الجيش الإسرائيلي وصف أبا عيسى بأنه ثالث قيادي عسكري بارز في الحزب تستهدفه إسرائيل منذ أكتوبر 2023. "
"وتولى أبو عيسى منصب رئيس الأركان قبل نحو عام خلفا لهيثم علي طباطبائي الذي قتل في غارة إسرائيلية على بيروت، وكان من القادة الذين عملوا على إعادة ترميم القدرات العسكرية للحزب بعد الحربين الأخيرتين، بحسب العربية والجزيرة نت. وتزامنت الغارة مع استمرار أنصار الحزب في قطع الطرق المؤدية إلى مطار بيروت الدولي، ما دفع السلطات إلى تعليق الرحلات صباح الأحد، في أطول احتجاجات منذ أسابيع على قرار الحكومة إحالة ملف تهريب أسلحة مرتبط بالحزب إلى المحكمة الأمنية العليا، بحسب الجزيرة نت. وأكد الحزب مقتل أبو عيسى، ولم يتسن التحقق من التفاصيل التي أعلنها الجيش الإسرائيلي من مصدر مستقل.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["العربية","https://www.alarabiya.net/arab-and-world/2026/12/27/%D8%AD%D8%B2%D8%A8-%D8%A7%D9%84%D9%84%D9%87-%D9%8A%D8%A4%D9%83%D8%AF-%D9%85%D9%82%D8%AA%D9%84-%D8%B1%D8%A6%D9%8A%D8%B3-%D8%A7%D8%B1%D9%83%D8%A7%D9%86%D9%87-%D8%A8%D8%BA%D8%A7%D8%B1%D8%A9-%D8%A7%D8%B3%D8%B1%D8%A7%D8%A6%D9%8A%D9%84%D9%8A%D8%A9-%D8%AC%D9%86%D9%88%D8%A8-%D8%A8%D9%8A%D8%B1%D9%88%D8%AA"],
["الشرق الأوسط","https://aawsat.com/%D8%A7%D9%84%D8%B9%D8%A7%D9%84%D9%85-%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A/%D8%A7%D9%84%D9%85%D8%B4%D8%B1%D9%82-%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A/5357260-%D8%AD%D8%B2%D8%A8-%D8%A7%D9%84%D9%84%D9%87-%D9%8A%D8%A4%D9%83%D8%AF-%D9%85%D9%82%D8%AA%D9%84-%D8%B1%D8%A6%D9%8A%D8%B3-%D8%A3%D8%B1%D9%83%D8%A7%D9%86%D9%87-%D8%A7%D9%84%D8%AD%D8%A7%D8%AC-%D8%A3%D8%A8%D9%88-%D8%B9%D9%8A%D8%B3%D9%89-%D9%81%D9%8A-%D8%BA%D8%A7%D8%B1%D8%A9-%D8%A5%D8%B3%D8%B1%D8%A7%D8%A6%D9%8A%D9%84%D9%8A%D8%A9"],
["الجزيرة نت","https://www.aljazeera.com/news/2026/12/27/israel-says-hezbollahs-chief-of-staff-targeted-in-strike-near-beirut"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 203, section: "Lebanon", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 202,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 191,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
