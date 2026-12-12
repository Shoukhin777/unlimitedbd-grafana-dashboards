# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit:raise ValueError("invalid text")
    return x
def run(d):
    uid=ident(d["uid"]);title=text(d["title"],120);source=ident(d["datasource_uid"]);refresh=d["refresh"]
    if refresh not in ("10s","30s","1m","5m"):raise ValueError("invalid refresh")
    ds={"type":"prometheus","uid":source}
    specs=[("Exporter availability","stat","none",[("source","unlimitedbd_network_source_up")]),("Traffic","timeseries","bps",[("receive","8 * rate(unlimitedbd_network_rx_bytes_total[5m])"),("transmit","8 * rate(unlimitedbd_network_tx_bytes_total[5m])")]),("Packets","timeseries","pps",[("receive","rate(unlimitedbd_network_rx_packets_total[5m])"),("transmit","rate(unlimitedbd_network_tx_packets_total[5m])")]),("Errors","timeseries","none",[("receive","rate(unlimitedbd_network_rx_errors_total[5m])"),("transmit","rate(unlimitedbd_network_tx_errors_total[5m])")]),("Drops","timeseries","none",[("receive","rate(unlimitedbd_network_rx_dropped_total[5m])"),("transmit","rate(unlimitedbd_network_tx_dropped_total[5m])")])]
    panels=[]
    for n,(heading,kind,unit,series) in enumerate(specs):
        panels.append({"id":n+1,"title":heading,"type":kind,"datasource":dict(ds),"gridPos":{"x":(n%2)*12,"y":(n//2)*8,"w":12,"h":8},"fieldConfig":{"defaults":{"unit":unit},"overrides":[]},"targets":[{"refId":chr(65+i),"expr":expr,"legendFormat":name,"datasource":dict(ds)} for i,(name,expr) in enumerate(series)]})
    return {"id":None,"uid":uid,"title":title,"schemaVersion":39,"version":1,"editable":True,"refresh":refresh,"time":{"from":"now-6h","to":"now"},"timezone":"browser","tags":["unlimitedbd","network"],"panels":panels}
