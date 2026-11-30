"""Generate public forecast JSON from Open-Meteo; no credentials needed."""
import json,time
from pathlib import Path
from datetime import datetime
from openmeteo import get_weather,PH
from province_weather import get_provinces

def export_forecasts(target,attempts=4,wait=310):
 day=str(datetime.now(PH).date())
 # Open-Meteo sometimes fails from shared runners; incomplete reads stay cached up to 300s, so wait longer between tries.
 for attempt in range(attempts):
  if attempt:time.sleep(wait)
  payloads={'weather.json':get_weather(day)}
  for region in ('Luzon','Visayas','Mindanao'):payloads['provinces-'+region.lower()+'.json']=get_provinces(region,day)
  bad=[name for name,data in payloads.items() if data.get('status')!='connected']
  if not bad:break
  print(f'Attempt {attempt+1}/{attempts} incomplete: '+', '.join(bad))
 else:raise SystemExit('Forecast update incomplete; previous public snapshots preserved.')
 target=Path(target);target.mkdir(parents=True,exist_ok=True)
 for name,data in payloads.items():(target/name).write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
 print('Updated six city forecasts and 82 provincial reference locations.')
if __name__=='__main__':
 import sys
 export_forecasts(sys.argv[1])
