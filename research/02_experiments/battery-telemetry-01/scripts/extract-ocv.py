import re,sys
t=open(sys.argv[1]).read()
def blk(name):
    b=re.search(name+r"\s*\{(.*?)\};",t,re.S).group(1)
    leg=[int(x) for x in re.findall(r"-?\d+",re.search(r"lut-row-legend\s*=(.*?);",b,re.S).group(1))]
    col=[int(x) for x in re.findall(r"\(?(-?\d+)\)?",re.search(r"lut-col-legend\s*=(.*?);",b,re.S).group(1))]
    data=[int(x) for x in re.findall(r"-?\d+",re.search(r"lut-data\s*=(.*?);",b,re.S).group(1))]
    assert len(data)==len(leg)*len(col),(name,len(data),len(leg),len(col))
    return leg,col,[data[i*len(col):(i+1)*len(col)] for i in range(len(leg))]
for name,var in (("pc-temp-v1-lut","qgro_ocv_chg"),("pc-temp-v2-lut","qgro_ocv_dis")):
    leg,col,rows=blk(r"qcom,"+name)
    c=col.index(25)
    print(f"/* ATL 4850 mAh qcom,{name}, 25 C column; {{pct*100, ocv in 100 uV}} */")
    print(f"static const struct qgro_ocv_pt {var}[] = {{")
    print("\n".join(f"\t{{ {p}, {r[c]} }}," for p,r in zip(leg,rows)))
    print("};")
