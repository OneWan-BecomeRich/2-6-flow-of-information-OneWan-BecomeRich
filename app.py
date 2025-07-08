# app.py
# 這段程式會將 Postman 的 JSON data 存成 data 變數，然後 isolate 一筆 dictionary

# 直接將您 Postman raw 貼上
data = [
    {"type":"programming","setup":"There are 10 types of people in this world...","punchline":"Those who understand binary and those who don't","id":28},
    {"type":"programming","setup":"Why did the designer break up with their font?","punchline":"Because it wasn't their type.","id":436},
    {"type":"general","setup":"The Sergeant-Major growled at the young soldier: I didn’t see you at camouflage training this morning.","punchline":"Thank you very much, sir.","id":387},
    {"type":"general","setup":"Why can't bicycles stand on their own?","punchline":"They are two tired","id":5},
    {"type":"general","setup":"What's red and bad for your teeth?","punchline":"A Brick.","id":268},
    {"type":"general","setup":"While I was sleeping my friends decided to write math equations on me.","punchline":"You should have seen the expression on my face when I woke up.","id":402},
    {"type":"general","setup":"Who did the wizard marry?","punchline":"His ghoul-friend","id":296},
    {"type":"general","setup":"What’s the advantage of living in Switzerland?","punchline":"Well, the flag is a big plus.","id":278},
    {"type":"general","setup":"Why did the burglar hang his mugshot on the wall?","punchline":"To prove that he was framed!","id":317},
    {"type":"general","setup":"What did celery say when he broke up with his girlfriend?","punchline":"She wasn't right for me, so I really don't carrot all.","id":158}
]

# isolate 第 3 筆 (index 2)
joke = data[2]

# print 這筆 joke 的內容
print(joke)

# 個別印出某些 key
print(joke['type'])
print(joke['setup'])
print(joke['punchline'])