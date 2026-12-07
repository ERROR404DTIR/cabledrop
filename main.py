#!/usr/bin/env python3
"""Estimate DC copper cable voltage drop using 20 C resistivity."""
import argparse,json

def calculate(length,current,area,voltage):
    if min(length,current,area,voltage)<=0: raise ValueError("All inputs must be positive.")
    resistance=.01724*(2*length)/area
    drop=current*resistance
    return {"loop_resistance_ohm":resistance,"drop_v":drop,"drop_percent":drop/voltage*100,"load_voltage_v":voltage-drop}

def main():
    p=argparse.ArgumentParser(description="DC copper cable voltage-drop estimator")
    for k,v in [("length",10),("current",5),("area",1.5),("voltage",12)]: p.add_argument("--"+k,type=float,default=v)
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    try:
        if a.self_test: assert abs(calculate(10,5,1.5,12)["drop_v"]-1.1493333333)<1e-8; print("Self-test passed."); return
        print(json.dumps(calculate(a.length,a.current,a.area,a.voltage),indent=2))
    except ValueError as e: p.error(str(e))
if __name__=="__main__": main()
