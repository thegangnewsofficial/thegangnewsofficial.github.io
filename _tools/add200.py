import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
assert 'number: 200,' not in a
imp="import kyivDnipro from './photos/kyiv-dnipro.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport aleyHillside from './photos/aley-hillside.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    200: { src: aleyHillside, alt: 'File photo: houses on a wooded hillside in Aley, in the mountains above Beirut', "
       "caption: 'Houses on a hillside in Aley, in Lebanon’s Mount Lebanon governorate, not from the events described.', "
       "credit: 'Peripitus / Wikimedia Commons, CC BY-SA 3.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="إسرائيل تعلن استهداف قيادي بارز في حزب الله بغارة على جبل لبنان"
detail=("شنّ الجيش الإسرائيلي، مساء السبت، غارة على شقة في مشروع سما السكني بمنطقة دوحة الحص في قضاء عاليه بمحافظة جبل لبنان، وقال إنه استهدف «قياديا بارزا» في الجناح العسكري لحزب الله بمنطقة جبل لبنان «لإزالة تهديد فوري»، دون أن يعلن هوية المستهدف أو مصيره، بحسب التلفزيون العربي. "
"ونقلت الأناضول عن المتحدثة باسم الجيش الإسرائيلي إيلا واوية البيان، وعن القناة 12 الإسرائيلية أن المستهدف هو رئيس أركان حزب الله بلال أبو عيسى، فيما ذكرت وكالة صفا أن الغارة أوقعت شهداء ومصابين، وقال التلفزيون العربي إن تقارير أولية تحدثت عن إصابة عدد من الأشخاص، ولم يصدر تعليق من حزب الله حتى مساء السبت. "
"وجاءت الغارة في يوم شهد تصعيدا بين الحزب والسلطات اللبنانية، إذ أغلق مناصرو حزب الله الطريق الرئيسي المؤدي إلى مطار بيروت الدولي منذ الظهر، بعد يوم من انتقاد الرئيس جوزيف عون والبطريرك الماروني بشارة الراعي للحزب، ودعا الحزب المواطنين غير المضطرين إلى تأجيل سفرهم وطالب شركات الطيران بإعادة النظر في مواعيد رحلاتها، بحسب لوريان لو جور. "
"ولم يتسن التحقق من حصيلة الضحايا ولا من هوية المستهدف من مصدر مستقل.")
assert chr(34) not in detail and chr(34) not in name
srcs=[["التلفزيون العربي","https://www.alaraby.com/news/%D8%BA%D8%A7%D8%B1%D8%A9-%D8%B9%D9%84%D9%89-%D8%AC%D8%A8%D9%84-%D9%84%D8%A8%D9%86%D8%A7%D9%86-%D8%A7%D9%84%D8%A7%D8%AD%D8%AA%D9%84%D8%A7%D9%84-%D9%8A%D8%B9%D9%84%D9%86-%D8%A7%D8%B3%D8%AA%D9%87%D8%AF%D8%A7%D9%81-%D9%82%D9%8A%D8%A7%D8%AF%D9%8A-%D8%A8%D8%A7%D8%B1%D8%B2-%D9%81%D9%8A-%D8%AD%D8%B2%D8%A8-%D8%A7%D9%84%D9%84%D9%87"],
["الأناضول","https://aa.com.tr/ar/%D8%AF%D9%88%D9%84%D9%8A/%D8%A5%D8%B3%D8%B1%D8%A7%D8%A6%D9%8A%D9%84-%D8%AA%D9%82%D8%B5%D9%81-%D8%B4%D9%82%D8%A9-%D8%A8%D8%AC%D8%A8%D9%84-%D9%84%D8%A8%D9%86%D8%A7%D9%86-%D9%88%D8%AA%D8%AF%D8%B9%D9%8A-%D8%A7%D8%B3%D8%AA%D9%87%D8%AF%D8%A7%D9%81-%D8%B1%D8%A6%D9%8A%D8%B3-%D8%A3%D8%B1%D9%83%D8%A7%D9%86-%D8%AD%D8%B2%D8%A8-%D8%A7%D9%84%D9%84%D9%87-/4172066"],
["صفا","https://safa.ps/post/427696/%D8%B4%D9%87%D8%AF%D8%A7%D8%A1-%D9%88%D9%85%D8%B5%D8%A7%D8%A8%D9%88%D9%86-%D8%A8%D8%BA%D8%A7%D8%B1%D8%A9-%D8%A5%D8%B3%D8%B1%D8%A7%D8%A6%D9%8A%D9%84%D9%8A%D8%A9-%D8%A7%D8%B3%D8%AA%D9%87%D8%AF%D9%81%D8%AA-%D9%85%D9%86%D8%B7%D9%82%D8%A9-%D8%AF%D9%88%D8%AD%D8%A9-%D8%A7%D9%84%D8%AD%D8%B5-%D8%AC%D9%86%D9%88%D8%A8-%D8%A8%D9%8A%D8%B1%D9%88%D8%AA"],
["لوريان لو جور","https://today.lorientlejour.com/article/1558888/evening-recap-hezbollah-blocks-road-to-airport-standoff-between-baghdad-and-kataeb-hezbollah-two-killed-in-riyadh.html"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 200, section: "Lebanon", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 199,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 188,')]
assert len(out)==len(lines)-1, (len(out),len(lines))
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
