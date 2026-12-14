#!/usr/bin/env python3
"""Smart School Bus Tracker Simulator."""
import math
from dataclasses import dataclass, field

@dataclass
class Stop:
    name:str; km_from_start:float; students:int
@dataclass
class Bus:
    route:str; stops:list; speed_kmh:float=28; capacity:int=40
    position_km:float=0; onboard:int=0; log:list=field(default_factory=list)

def haversine_km(lat1,lon1,lat2,lon2):
    R=6371; p=math.radians
    a=math.sin(p(lat2-lat1)/2)**2+math.cos(p(lat1))*math.cos(p(lat2))*math.sin(p(lon2-lon1)/2)**2
    return 2*R*math.asin(math.sqrt(a))

def simulate(bus, traffic_factor=1.0, speed_limit=40):
    """Advance stop by stop; traffic_factor >1 means slower."""
    clock_min=7*60  # 7:00 AM start
    print(f"Route {bus.route} | capacity {bus.capacity} | avg speed {bus.speed_kmh} km/h | traffic x{traffic_factor}")
    prev=0
    for stop in bus.stops:
        dist=stop.km_from_start-prev; prev=stop.km_from_start
        travel=dist/bus.speed_kmh*60*traffic_factor
        clock_min+=travel
        hh,mm=int(clock_min//60),int(clock_min%60)
        eta_alert="PARENT ALERT sent (bus 5 min away)" if travel>=5 else "parent alert: bus arriving"
        bus.onboard+=stop.students
        flag=" OVER CAPACITY!" if bus.onboard>bus.capacity else ""
        msg=f"{hh:02d}:{mm:02d}  {stop.name:<18} +{stop.students} students (onboard {bus.onboard}){flag} | {eta_alert}"
        bus.log.append(msg); print(msg)
        clock_min+=1  # 1 min boarding halt
    total_km=bus.stops[-1].km_from_start
    print(f"School reached. Route {total_km} km, {bus.onboard} students, finish {int(clock_min//60):02d}:{int(clock_min%60):02d}")
    if bus.speed_kmh>speed_limit: print(f"WARNING: speed {bus.speed_kmh} exceeds school limit {speed_limit} km/h")
    return bus.log

def demo():
    stops=[Stop("Depot",0,0),Stop("MG Road",2.1,8),Stop("Lake View",4.5,11),
           Stop("Temple Circle",6.8,9),Stop("Railway Colony",9.2,7),Stop("New Look School",11.5,0)]
    simulate(Bus("R-7 Sagwara",stops),traffic_factor=1.25)
    print()
    print(f"GPS check Sagwara->Dungarpur approx: {haversine_km(23.67,74.25,23.84,73.71):.1f} km straight-line")

if __name__=="__main__": demo()
