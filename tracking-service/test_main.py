from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health(): assert client.get('/health').status_code==200
def test_eta(): assert client.get('/eta?distance_km=100&average_speed_kmh=50').json()['eta_minutes']==120
def test_gps_event_and_duplicate():
    payload={'event_id':'event-100','shipment_id':'RS-100','vehicle_id':'VH-1','latitude':22.7,'longitude':75.8,'recorded_at':'2026-12-10T10:00:00Z'}
    assert client.post('/events',json=payload).json()['duplicate'] is False
    assert client.post('/events',json=payload).json()['duplicate'] is True
def test_invalid_coordinates():
    payload={'event_id':'bad-event','shipment_id':'RS-100','vehicle_id':'VH-1','latitude':120,'longitude':75,'recorded_at':'2026-12-10T10:00:00Z'}
    assert client.post('/events',json=payload).status_code==422

def test_latest_position_uses_event_timestamp_not_arrival_order():
    late={'event_id':'late-event','shipment_id':'RS-200','vehicle_id':'VH-LATE','latitude':22.0,'longitude':75.0,'recorded_at':'2026-12-10T09:00:00Z'}
    newest={'event_id':'newest-event','shipment_id':'RS-200','vehicle_id':'VH-LATE','latitude':23.0,'longitude':76.0,'recorded_at':'2026-12-10T11:00:00Z'}
    client.post('/events',json=newest)
    client.post('/events',json=late)
    result=client.get('/vehicles/VH-LATE/latest').json()
    assert result['latitude']==23.0

def test_route_optimizer_sequences_all_stops():
    payload={'start_latitude':22.7,'start_longitude':75.8,'stops':[{'id':'A','latitude':22.8,'longitude':75.9},{'id':'B','latitude':23.2,'longitude':77.4}], 'average_speed_kmh':40}
    result=client.post('/routes/optimize',json=payload)
    assert result.status_code==200
    assert {x['id'] for x in result.json()['stops']}=={'A','B'}
