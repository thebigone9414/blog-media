import re,sys,json
for fn in sys.argv[1:]:
    s=open(fn).read(); paras=[p for p in s.split('\n\n') if p.strip()]
    narr=[p for p in paras if not p.startswith(('![','---','→','[함께')) and '{.size=' not in p and not re.match(r'^\[.*\]\(https',p)]
    L=[len(re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',re.sub(r'\{\.bg=[^}]*\}','',p))) for p in narr]
    single=[p for p in narr if len(re.findall(r'[다요]\.',p))<=1]
    r={"honorific":len(re.findall('습니다|입니다|됩니다|세요',s)),"zwsp":s.count('\u200b'),"bold":s.count('**'),"dash":len(re.findall('[—–]',s)),"heading":len(re.findall(r'^#',s,re.M)),"table":len(re.findall(r'^\|',s,re.M)),"compute":s.count('컴퓨트'),
       "images":s.count('![') ,"subheads":len(re.findall(r'^\d\. .*\{\.size=24',s,re.M)),"dividers":s.count('--- {.line2}'),"highlight":s.count('{.bg='),"narrParas":len(narr),"avgLen":round(sum(L)/len(L),1),"maxLen":max(L),"singleSentenceParas":len(single),"chars":sum(L)}
    print(fn,json.dumps(r,ensure_ascii=False))
