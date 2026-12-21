import json,urllib.request,datetime
watch=json.load(open('watchlist.json')); out=[]
for w in watch:
    url=f"https://query1.finance.yahoo.com/v8/finance/chart/{w['symbol']}?interval=5m&range=1d"
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
    try:
        d=json.load(urllib.request.urlopen(req,timeout=20))
        price=d['chart']['result'][0]['meta']['regularMarketPrice']
    except Exception as e:
        price=None
    status='unknown'
    if price:
        status='TARGET HIT' if price>=w['target'] else 'STOP HIT' if price<=w['stop'] else 'open'
    out.append({**w,'price':price,'status':status,
      'pnl_pct':round((price/w['entry']-1)*100,2) if price else None})
    print(w['symbol'],price,status)
json.dump({'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'trades':out},open('alerts.json','w'),indent=2)
