"""Illustrative steady-state motor/inverter calculations; not a validated machine model."""
import math

def analyze(rpm, torque_nm, line_current_a, phase_resistance_ohm=0.08, inverter_efficiency=0.97):
    omega=rpm*2*math.pi/60
    mech_w=torque_nm*omega
    copper_w=3*line_current_a**2*phase_resistance_ohm
    motor_input_w=mech_w+copper_w
    dc_input_w=motor_input_w/inverter_efficiency
    return mech_w,copper_w,dc_input_w,100*mech_w/dc_input_w if dc_input_w else 0

def main():
    print("rpm | torque Nm | mech kW | copper loss W | DC input kW | estimated %")
    for rpm,torque,current in [(1000,40,18),(2500,65,32),(4500,48,42),(7000,25,38)]:
        p,loss,dc,eff=analyze(rpm,torque,current)
        print(f"{rpm:4d} | {torque:9.1f} | {p/1000:7.2f} | {loss:13.0f} | {dc/1000:11.2f} | {eff:10.1f}")
if __name__=="__main__": main()
