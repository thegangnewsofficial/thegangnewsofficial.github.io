import re
APP='/downloads/gn3/src/App.tsx'
a=open(APP,encoding='utf-8').read()
imp="import blueNileHero from './photos/blue-nile-hero.jpg';"
assert imp in a
a=a.replace(imp, imp+"\nimport stPetersHero from './photos/st-peters-hero.jpg';",1)
anchor="const images: Record<number, { src: string; alt: string; caption: string; credit: string }> = {\n"
entry=("    191: { src: stPetersHero, alt: 'واجهة كاتدرائية القديس بطرس في الفاتيكان', "
       "caption: 'واجهة كاتدرائية القديس بطرس في الفاتيكان. صورة أرشيفية وليست من الحدث.', "
       "credit: 'فياتشيسلاف أرجنبرغ / ويكيميديا كومنز، رخصة CC BY 4.0' },\n")
assert anchor in a
a=a.replace(anchor, anchor+entry,1)
name="Pope Leo XIV laments the darkness of wars and warns on AI in Christmas message"
detail=("Pope Leo XIV called for an awakening of the world’s conscience in his Christmas Day Urbi et Orbi address, lamenting what he called the darkness and cold suffered by children in Ukraine, Gaza and Sudan, The Associated Press reported. Addressing about 25,000 people in St Peter’s Square, the first American pope said: “Let us wake up, let us rise and let us recover our awareness of what it means to be human and to act with humanity.” "
"The Guardian reported that Leo decried the darkness of wars, saying the baby Jesus is born in the gloom of the night to illuminate the darkness of our world, and asking how resistant that darkness is. He spoke of the seemingly endless war in Sudan, said people in Gaza were not receiving sufficient aid, condemned grave violations of international humanitarian law, and repeated his warnings about the risks linked to artificial intelligence. "
"According to the AP, he also lamented the growing number of civilian victims in Ukraine during a fragile two-day truce and called for aid to reach those in need. The BBC reported that the blessing ended with the pope’s traditional Christmas and New Year greetings in dozens of languages.")
assert '"' not in detail and '"' not in name
srcs=[["The Associated Press","https://apnews.com/article/vatican-pope-leo-christmas-ai-4af28768a48ee51e052a2bcdfdc97d3e"],
["The Guardian","https://www.theguardian.com/world/2026/dec/25/pope-leo-laments-darkness-of-wars-warns-ai-risks-christmas-message"],
["BBC News","https://www.bbc.com/news/articles/crp331wp7gnlo"]]
srcs_ts=", ".join('["%s", "%s"]'%(n,u) for n,u in srcs)
obj='    { number: 191, section: "World", name: "%s", detail: "%s", sources: [%s] },\n'%(name,detail,srcs_ts)
anchor2='    { number: 190,'
assert anchor2 in a
a=a.replace(anchor2, obj+anchor2,1)
lines=a.split('\n')
out=[l for l in lines if not l.startswith('    { number: 179,')]
assert len(out)==len(lines)-1, 'delete oldest failed'
a='\n'.join(out)
open(APP,'w',encoding='utf-8').write(a)
print('numbers:',re.findall(r'number: (\d+)',a)[:14])
print('import ok:', 'stPetersHero' in a)
