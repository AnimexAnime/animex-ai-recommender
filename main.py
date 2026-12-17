"""ANiMExANiME Universe TECH - AI Recommender. Free, private, offline. TSGG community."""
import math, re, sys
CATALOG=[
 {"title":"Neon Sky Quest","tags":"anime action adventure space hero"},
 {"title":"Pixel Kingdom","tags":"game pixel adventure fantasy quest"},
 {"title":"Cyber Guardian","tags":"cybersecurity tech hacker defense ai"},
 {"title":"Starlight Academy","tags":"anime school romance drama"},
 {"title":"Robot Heart","tags":"ai robot sci-fi space drama"},
 {"title":"Dungeon Dash","tags":"game dungeon action fantasy"},
]
def vec(s):
    d={}
    for w in re.findall(r"[a-z]+", s.lower()): d[w]=d.get(w,0)+1
    return d
def cosine(a,b):
    dot=sum(a[k]*b.get(k,0) for k in a)
    na=math.sqrt(sum(v*v for v in a.values())); nb=math.sqrt(sum(v*v for v in b.values()))
    return dot/(na*nb) if na and nb else 0.0
def recommend(query, top=3):
    q=vec(query)
    ranked=sorted(CATALOG, key=lambda x: cosine(q, vec(x["tags"])), reverse=True)
    return [(x["title"], round(cosine(q, vec(x["tags"])),3)) for x in ranked[:top]]
if __name__=="__main__":
    q=" ".join(sys.argv[1:]) or input("What do you like? ")
    for title,score in recommend(q): print(f"{score:.3f}  {title}")
