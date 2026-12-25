import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
app=open(APP,encoding='utf-8').read(); s=open(IDX,encoding='utf-8').read()
m=re.search(r'(    \{ number: 192, section: "Middle East", name: ")(.*?)(", detail: ")(.*?)(", sources: \[)(.*?)(\] \},\n)', app, re.S)
assert m, 'story 192 not found'
old_detail=m.group(4)
extra=(" وسجلت هيئة عمليات التجارة البحرية البريطانية في 24 ديسمبر حادثين قبالة عمان: ناقلة أصابها مقذوف مجهول وهي راسية على بعد 22 ميلا بحريا شمال صُحار مع وقوع إصابات، وحادثة أخرى قبالة شناص قال بيان معدل إن المقذوف أصاب قاطرة مرتبطة بناقلة لا الناقلة نفسها، بحسب «رويترز»، ولم تذكر بيانات الهيئة ألغاما في هذه الحوادث. "
"وفي 25 ديسمبر سجلت الهيئة إصابة ناقلة بمقذوف مجهول على بعد 66 ميلا بحريا شمال شرق الجبيل. "
"وذكرت «بلومبرغ» نقلا عن وسيط تأمين أن أقساط مخاطر الحرب لعبور مضيق هرمز ارتفعت إلى نحو 7 في المئة من قيمة السفينة بعد أن كانت نحو 5 في المئة، أي ما يعادل نحو 7 ملايين دولار لتأمين ناقلة قيمتها 100 مليون دولار.")
new_detail=old_detail+extra
assert '"' not in extra
new_srcs=m.group(6)+', ["Reuters via gCaptain", "https://gcaptain.com/two-tankers-attacked-off-oman-ukmto-says/"], ["Bloomberg via gCaptain", "https://gcaptain.com/hormuz-war-insurance-costs-rise-after-latest-wave-of-attacks/"]'
app=app[:m.start()]+m.group(1)+m.group(2)+m.group(3)+new_detail+m.group(4-1)+new_srcs+m.group(7)+app[m.end():]
open(APP,'w',encoding='utf-8').write(app)
old_esc=html.escape(old_detail); new_esc=html.escape(new_detail)
assert old_esc in s, 'hero detail not found in index.html'
s=s.replace(old_esc,new_esc,1)
links=[("الجزيرة نت","https://www.aljazeera.com/news/liveblog/2026/12/25/iran-war-live-us-says-iran-lying-about-tankers-hitting-mines-in-hormuz"),
("الأناضول","https://www.aa.com.tr/en/middle-east/iran-says-2-tankers-hit-mines-catch-fire-east-of-strait-of-hormuz/4171379"),
("The Defense Post","https://thedefensepost.com/2026/12/25/us-says-iran-is-lying-about-tankers-hitting-mines-in-strait-of-hormuz/"),
("يورونيوز","https://www.euronews.com/2026/12/24/iran-says-four-oil-tankers-hit-sea-mines-and-caught-fire-in-strait-of-hormuz"),
("Reuters via gCaptain","https://gcaptain.com/two-tankers-attacked-off-oman-ukmto-says/"),
("Bloomberg via gCaptain","https://gcaptain.com/hormuz-war-insurance-costs-rise-after-latest-wave-of-attacks/")]
new_line='<p class="src">المصادر: '+', '.join('<a href="%s" rel="noopener">%s</a>'%(u,html.escape(n)) for n,u in links)+'</p>'
m2=re.search(r'<p class="src">المصادر: .*?</p>', s, re.S)
assert m2, 'hero sources not found'
s=s[:m2.start()]+new_line+s[m2.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('ok; detail len',len(new_detail))
