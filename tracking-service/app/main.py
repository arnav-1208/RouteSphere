from datetime import datetime, timezone
from math import radians, sin, cos, sqrt, atan2
from typing import List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="RouteSphere Tracking & Route Service", version="1.0.0", description="GPS ingestion, ETA estimation and route sequencing")
EVENTS = {}
class GPSEvent(BaseModel):
    event_id: str = Field(min_length=3, max_length=120)
    shipment_id: str
    vehicle_id: str
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    recorded_at: datetime
class Stop(BaseModel):
    id: str
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    service_minutes: int = Field(default=10, ge=0, le=240)
class OptimizeRequest(BaseModel):
    start_latitude: float = Field(ge=-90, le=90)
    start_longitude: float = Field(ge=-180, le=180)
    stops: List[Stop] = Field(min_length=1, max_length=100)
    average_speed_kmh: float = Field(default=40, gt=1, le=120)
    capacity_kg: Optional[float] = Field(default=None, gt=0)

def distance_km(a_lat, a_lon, b_lat, b_lon):
    r=6371.0; dlat=radians(b_lat-a_lat); dlon=radians(b_lon-a_lon)
    x=sin(dlat/2)**2+cos(radians(a_lat))*cos(radians(b_lat))*sin(dlon/2)**2
    return 2*r*atan2(sqrt(x),sqrt(1-x))

@app.get('/health')
def health(): return {'status':'ok','service':'routesphere-tracking','timestamp':datetime.now(timezone.utc).isoformat()}

@app.post('/events')
def ingest(event: GPSEvent):
    if event.event_id in EVENTS: return {'accepted':True,'duplicate':True,'event_id':event.event_id}
    EVENTS[event.event_id]=event.model_dump()
    return {'accepted':True,'duplicate':False,'event_id':event.event_id}

@app.get('/vehicles/{vehicle_id}/latest')
def latest(vehicle_id: str):
    matches=[e for e in EVENTS.values() if e['vehicle_id']==vehicle_id]
    if not matches: raise HTTPException(status_code=404,detail='No GPS events found for vehicle')
    event=max(matches,key=lambda e:e['recorded_at'])
    return {'vehicle_id':vehicle_id,'shipment_id':event['shipment_id'],'latitude':event['latitude'],'longitude':event['longitude'],'recorded_at':event['recorded_at']}

@app.post('/routes/optimize')
def optimize(req: OptimizeRequest):
    remaining=req.stops.copy(); lat,lon=req.start_latitude,req.start_longitude; ordered=[]; total=0.0; minutes=0
    while remaining:
        stop=min(remaining,key=lambda s:distance_km(lat,lon,s.latitude,s.longitude))
        d=distance_km(lat,lon,stop.latitude,stop.longitude); total+=d; minutes+=round(d/req.average_speed_kmh*60)+stop.service_minutes
        ordered.append({'id':stop.id,'leg_distance_km':round(d,2),'estimated_arrival_minutes':minutes})
        lat,lon=stop.latitude,stop.longitude; remaining.remove(stop)
    return {'stops':ordered,'total_distance_km':round(total,2),'estimated_duration_minutes':minutes,'algorithm':'nearest-neighbour heuristic','limitations':'Approximate solution; does not guarantee a globally optimal route and does not model live traffic or time windows.'}

@app.get('/eta')
def eta(distance_km: float, average_speed_kmh: float=40):
    if distance_km<0 or average_speed_kmh<=0: raise HTTPException(status_code=400,detail='Distance and speed must be positive')
    return {'distance_km':distance_km,'average_speed_kmh':average_speed_kmh,'eta_minutes':round(distance_km/average_speed_kmh*60)}
