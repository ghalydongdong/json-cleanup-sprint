import os

CODE = """const fs=require('fs');let d='';process.stdin.setEncoding('utf8');process.stdin.on('data',c=>d+=c).on('end',()=>{const a=JSON.parse(d),m=new Map();for(const r of a)if(!m.has(r.id))m.set(r.id,r);const o=[...m.values()].sort((x,y)=>x.id<y.id?-1:x.id>y.id?1:0);process.stdout.write(JSON.stringify(o));});
"""

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CODE)
