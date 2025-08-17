# Compilation Queries with Rule Text

This document shows each compilation query along with the actual text of the rules that were compiled for it.

## Query 1: Aerodynamic/Aerodynamics

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Aerodynamic/Aerodynamics`. Answer with only the ...

**Number of Rules Found:** 32

**Rules and Their Text:**

### T.7
```
BODYWORK AND AERODYNAMIC DEVICES
```

### T.7.1
```
Aerodynamic Devices
```

### T.7.1.1
```
Aerodynamic Device
A part on the vehicle which guides airflow for purposes including generation of downforce
and/or change of drag.
Examples include but are not limited to: wings, undertray, splitter, endplates, vanes
```

### T.7.1.3
```
All Aerodynamic Devices must meet:
a. The mounting system provides sufficient rigidity in the static condition
b. The Aerodynamic Devices do not oscillate or move excessively when the vehicle is
moving. Refer to IN.8.2
```

### T.7.2.1
```
Conventionally designed Bodywork or a nose cone is not considered an Aerodynamic Device
```

### T.7.2.2
```
Bodywork, a nose cone, or another component mounted to the vehicle is an Aerodynamic
Device if is designed to, or may possibly, produce force due to aerodynamic effects
```

### T.7.3.1
```
All Aerodynamic Device limitations are measured:
a. With the wheels pointing in the straight ahead position
b. Without a driver in the vehicle
The intent is to standardize the measurement, see GR.6.4.1
```

### T.7.3.3
```
Rear Aerodynamic Zone
The volume that is:
• Rearward of the Head Restraint Plane
• Inboard of two vertical planes parallel to the centerline of the chassis touching the inside
of the rear tires at the height of the hub centerline
```

### T.7.4
```
Location
Any part of any Aerodynamic Device or Bodywork must meet V.1.1 and V.1.4.1
```

### T.7.5
```
Length
In plan view, any part of any Aerodynamic Device must be:
a. No more than 700 mm forward of the fronts of the front tires
b. No more than 250 mm rearward of the rear of the rear tires
```

*... and 22 more rules*

---

## Query 2: Tractive System

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Tractive System`. Answer with only the rule numb...

**Number of Rules Found:** 119

**Rules and Their Text:**

### F.1.10
```
Primary Structure
The combination of the following components:
• Front Bulkhead and Front Bulkhead Support
• Front Hoop, Main Hoop, Roll Hoop Braces and Supports
• Side Impact Structure
• (EV Only) Tractive System Protection and Rear Impact Protection
• Any Frame Members, guides, or supports that transfer load from the Driver Restraint
System
```

### F.11
```
TRACTIVE SYSTEM (EV ONLY)
Tractive System Location and Protection are subject to approval during SES review and
Technical Inspection.
```

### F.11.1.3
```
Tractive System (EV.1.1) components including cables and wiring other than those in F.11.1.2
above must be contained inside one or both of:
• The Rollover Protection Envelope F.1.13
• Structure meeting F.5.16 Component Protection
```

### F.11.2.1
```
Side Impact Protection
a. All Accumulator Containers must be protected from side impact by structure Equivalent
to Side Impact Structure (F.6.4, F.7.5)
The Accumulator Container must not be part of the Equivalent structure.
b. Accumulator Container side impact protection must go to a minimum height that is the
lower of the two:
• The height of the Upper Side Impact Structure
• The top of the Accumulator Container at that point
c. Tractive System components other than Accumulator Containers in a position below 350
mm from the ground must be protected from side impact by structure that meets F.5.16
Component Protection
```

### F.11.2.2
```
Rear Impact Protection
a. All Accumulator Containers must be protected from rear impact:
• When the rear impact structure is 100 mm or less from an Accumulator Container,
the structure must be Equivalent to Side Impact Structure (F.6.4, F.7.5)
• When the rear impact structure is more than 100 mm from an Accumulator
Container, the structure must meet F.5.16 Component Protection
• The Accumulator Container must not be part of the Equivalent structure.
b. The Rear Impact Protection for the Accumulator Container must:
• Go to the Upper Side Impact Height at minimum
• Have a structural and triangulated load path from the top of the Rear Impact
Protection to the Upper Side Impact Structure F.6.4, F.7.5 at the Main Hoop
• Have a structural and triangulated load path from the bottom of the Rear Impact
Protection to the Lower Side Impact Structure F.6.4, F.7.5 at the Main Hoop
c. Other Tractive System components in a position below 350 mm from the ground must be
protected from rear impact by structure meeting F.5.16 Component Protection
d. Differential mounts or a plate behind upper and lower rear impact tubes may be used as
Rear Impact Protection.
If used, the mounts or plate must be 25 mm or more larger at both the top and bottom
of the upper and lower tubes
```

### T.1.8.1
```
Requirement
A Firewall(s) must separate the driver compartment and any portion of the Driver Harness
from:
a. All components of the Fuel System, the engine oil, the liquid cooling systems, any lithium
batteries
b. (EV only) All Tractive System components other than Outboard Wheel Motors EV.4.1.3
where mounted at the wheels or on the front control arms
```

### T.1.9
```
Tractive System Firewalls (EV Only)
```

### T.1.9.1
```
Tractive System Firewalls must meet the requirements of T.1.8 above
```

### T.1.9.2
```
Tractive System Firewalls must be:
a. Made of aluminum
b. Grounded, refer to EV.6.7 Grounding
```

### T.4.3.3
```
The BSE or switch signals must be sent directly to a controller using an analogue signal or via a
digital data transmission bus such as CAN or FlexRay
Any failure of the BSE or BSE wiring that persists more than 100 msec must be detectable by
the controller and treated like an implausibility and power to the (IC) electronic throttle / (EV)
Motor(s) must be immediately stopped completely.
(EV only) It is not necessary to completely deactivate the Tractive System, the motor
controller(s) stopping power to the motor(s) is sufficient.
```

*... and 109 more rules*

---

## Query 3: Shutdown System

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Shutdown System`. Answer with only the rule numb...

**Number of Rules Found:** 95

**Rules and Their Text:**

### IC.9
```
SHUTDOWN SYSTEM
```

### EV.7
```
SHUTDOWN SYSTEM
```

### IC.9.1
```
Shutdown Circuit
```

### IC.9.1.1
```
The Shutdown Circuit consists of the following components:
a. Primary Master Switch IC.9.3
b. Cockpit Main Switch IC.9.4
c. (ETC Only) Brake System Plausibility Device (BSPD) IC.4.8
d. Brake Overtravel Switch (BOTS) T.3.3
e. Inertia Switch (if used) T.9.4
```

### IC.9.1.2
```
The team must be able to demonstrate all features and functions of the Shutdown Circuit and
components at Technical Inspection
```

### IC.9.1.3
```
The international electrical symbol (a red spark on a white edged blue triangle) must be near
OFF
both the Primary Master Switch and Cockpit Main Switch.
```

### IC.9.2
```
Shutdown Circuit Operation
```

### IC.9.2.1
```
The Shutdown Circuit must Open upon operation of, or detection from any of the components
listed in IC.9.1.1
```

### IC.9.2.2
```
When the Shutdown Circuit Opens, it must:
a. Stop the engine
b. Disconnect power to the:
• Fuel Pump(s)
• Ignition
• (ETC only) Electronic Throttle IC.4.1.1
```

### IC.9.3
```
Primary Master Switch
```

*... and 85 more rules*

---

## Query 4: Accelerator Pedal Position Sensor/APPS

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Accelerator Pedal Position Sensor/APPS`. Answer ...

**Number of Rules Found:** 39

**Rules and Their Text:**

### T.4.2
```
Accelerator Pedal Position Sensor - APPS
```

### IC.4.5
```
Accelerator Pedal Position Sensor - APPS
Refer to T.4.2 for specific requirements of the APPS
```

### EV.4.5
```
Accelerator Pedal Position Sensor - APPS
Refer to T.4.2 for specific requirements of the APPS
```

### T.4.2.1
```
The Accelerator Pedal must actuate the APPS T.1.4.1
a. Two springs must be used to return the foot pedal to 0% Pedal Travel
b. Each spring must be capable of returning the pedal to 0% Pedal Travel with the other
disconnected. The springs in the APPS are not acceptable pedal return springs.
```

### T.4.2.2
```
Two or more electrically separate sensors must be used as APPSs. A single OEM type APPS
with two completely separate sensors in a single housing is acceptable.
```

### T.4.2.3
```
The APPS sensors must have different transfer functions which meet one of the two:
• Each sensor has different gradients and/or offsets to the other(s). The circuit must have
a pull-up or pull-down resistor to bring an open circuit input to 0% Pedal Travel
• An OEM pedal sensor with opposite slopes. Non OEM opposite slope sensor
configurations require prior approval.
The intent is that in a short circuit the APPSs will only agree at 0% Pedal Travel
```

### T.4.2.4
```
Implausibility is defined as a deviation of more than 10% Pedal Travel between the sensors or
other failure as defined in this Section T.4.2. Use of values larger than 10% Pedal Travel
require justification in the ETC Systems Form and may not be approved
```

### T.4.2.5
```
If an Implausibility occurs between the values of the APPSs and persists for more than 100
msec, the power to the (IC) Electronic Throttle / (EV) Motor(s) must be immediately stopped
completely.
(EV only) It is not necessary to Open the Shutdown Circuit, the motor controller(s) stopping
the power to the Motor(s) is sufficient.
```

### T.4.2.6
```
If three sensors are used, then in the case of an APPS failure, any two sensors that agree
within 10% Pedal Travel may be used to define the (IC) throttle position / (EV) torque target
and the 3rd APPS may be ignored.
```

### T.4.2.7
```
Each APPS must be able to be checked during Technical Inspection by having one of the two:
• A separate detachable connector that enables a check of functions by unplugging it
• An inline switchable breakout box available that allows disconnection of each APPS
signal.
```

*... and 29 more rules*

---

## Query 5: Brake Pedal

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Brake Pedal`. Answer with only the rule numbers ...

**Number of Rules Found:** 16

**Rules and Their Text:**

### T.3.2
```
Brake Pedal, Pedal Box and Mounting
```

### T.3.2.1
```
The Brake Pedal must be one of:
• Fabricated from steel or aluminum
• Machined from steel, aluminum or titanium
```

### T.3.2.2
```
The Brake Pedal and associated components design must withstand a minimum force of 2000
N without any failure of the Brake System, pedal box, chassis mounting, or pedal adjustment
This is not a design criteria. The Brake Pedal and Brake System may be tested by pressing the
pedal with the maximum force that can be exerted by any official when seated normally
```

### T.3.2.3
```
Failure of non-loadbearing components in the Brake System or pedal box must not interfere
with Brake Pedal operation or Brake System function
```

### T.3.2.4
```
(EV only) Additional requirements for Electric Vehicles:
a. The first 90% of the Brake Pedal travel may be used to regenerate energy without
actuating the hydraulic brake system.
b. The remaining Brake Pedal travel must directly actuate the hydraulic brake system.
Brake energy regeneration may stay active.
```

### T.3.3.1
```
The vehicle must have a Brake Over Travel Switch (BOTS). Brake pedal travel exceeding the
normal range will actuate the switch
```

### T.4.3.1
```
The vehicle must have a sensor or switch to measure brake pedal position or brake system
pressure
```

### EV.4.7
```
APPS / Brake Pedal Plausibility Check
```

### EV.7.7.1
```
The vehicle must have a standalone nonprogrammable circuit to check for simultaneous
braking and high power output
The BSPD must be provided in addition to the APPS / Brake Pedal Plausibility Check (EV.4.7)
```

### EV.7.7.4
```
The team must have a test to demonstrate BSPD operation at Electrical Technical Inspection.
a. Power must not be sent to the Motor(s) of the vehicle during the test
b. The test must prove the function of the complete BSPD in the vehicle, including the
current sensor
The suggested test would introduce a current by a separate wire from an external power
supply simulating the Tractive System current while pressing the brake pedal
```

*... and 6 more rules*

---

## Query 6: Suspension

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Suspension`. Answer with only the rule numbers (...

**Number of Rules Found:** 36

**Rules and Their Text:**

### V.3
```
SUSPENSION AND STEERING
```

### V.3.1
```
Suspension
```

### V.3.1.1
```
The vehicle must have a fully operational suspension system with shock absorbers, front and
rear, with usable minimum wheel travel of 50 mm, with a driver seated.
```

### V.3.1.2
```
Officials may disqualify vehicles which do not represent a serious attempt at an operational
suspension system, or which demonstrate handling inappropriate for an autocross circuit.
```

### V.3.1.3
```
All suspension mounting points must be visible at Technical Inspection by direct view or by
removing any covers.
```

### V.3.1.4
```
Fasteners in the Suspension system are Critical Fasteners, see T.8.2
```

### V.3.1.5
```
All spherical rod ends and spherical bearings on the suspension and steering must be one of:
• Mounted in double shear
• Captured by having a screw/bolt head or washer with an outside diameter that is larger
than spherical bearing housing inside diameter.
```

### V.3.2.4
```
The steering system must have positive steering stops that prevent the steering linkages from
locking up (the inversion of a four bar linkage at one of the pivots). The stops:
a. Must prevent the wheels and tires from contacting suspension, bodywork, or Chassis
during the track events
b. May be placed on the uprights or on the rack
```

### F.3.4.3
```
Where Welded tubing reinforcements are required (such as inserts for bolt holes or material
to support suspension cutouts), Equivalence of the Welded tube and reinforcement must be
shown to the original Non Welded tube in the SES
```

### F.5.4.3
```
Bolted connections in the Primary Structure using tabs or brackets must have an edge
distance ratio “e/D” of 1.5 or higher
“D” equals the hole diameter. “e” equals the distance from the edge of the hole to the nearest
free edge
Tabs attaching the Suspension to the Primary Structure are NOT “in the Primary Structure”
```

*... and 26 more rules*

---

## Query 7: Battery

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Battery`. Answer with only the rule numbers (i.e...

**Number of Rules Found:** 11

**Rules and Their Text:**

### F.10.4.3
```
Exterior and interior walls must cover a minimum of 75% of each face of the battery segments
```

### T.9.2.4
```
Any wet cell battery located in the driver compartment must be enclosed in a nonconductive
marine type container or equivalent.
```

### T.9.2.5
```
Batteries or battery packs based on lithium chemistry must meet one of the two:
a. Have a rigid, sturdy casing made from Nonflammable Material
b. A commercially available battery designed as an OEM style replacement
```

### IC.9.3.2
```
Function - the Primary Master Switch must:
a. Disconnect power to ALL electrical circuits, including the battery, alternator, lights, fuel
pump(s), ignition and electrical controls.
All battery current must flow through this switch
b. Be direct acting, not act through a relay or logic.
```

### EV.1.3
```
Accumulator
All the battery cells or super capacitors that store the electrical energy to be used by the
Tractive System
```

### EV.6.6.3
```
Each parallel element of multiple parallel battery cells, capacitors, strings of battery cells,
strings of capacitors, or conductors must have individual Overcurrent Protection.
```

### EV.6.6.5
```
Battery packs with Low Voltage or non voltage rated fusible links for cell connections may be
used when all three conditions are met:
• An Overcurrent Protection device rated at less than or equal to one third the sum of the
parallel fusible links and complying with EV.6.6.2.b above is connected in series.
• The AMS can detect an open fusible link and will Open the Shutdown Circuit EV.7.2.2 if a
fault is detected.
• Fusible link current rating is specified in manufacturer’s data or suitable test data is
provided.
```

### EV.7.7.2
```
The BSPD must Open the Shutdown Circuit EV.7.2.2 when the two of these exist:
• Demand for Hard Braking EV.4.6
• Motor/Accumulator current is at a level where 5 kW of electrical power in the DC circuit
is delivered to the Motor(s) at the nominal battery voltage
The BSPD may delay opening the shutdown circuit up to 0.5 sec to avoid false trips
```

### EV.6.6.2
```
Unless otherwise allowed in the Rules, all Overcurrent Protection devices must:
a. Be rated for the highest voltage in the systems they protect.
Overcurrent Protection devices used for DC must be rated for DC and must carry a DC
rating equal to or more than the system voltage
b. Have a continuous current rating less than or equal to the continuous current rating of
any electrical component that it protects
c. Have an interrupt current rating higher than the theoretical short circuit current of the
system that it protects
```

### EV.7.2.2
```
When the Shutdown Circuit Opens:
a. The Tractive System must Shutdown
b. All Accumulator current flow must stop immediately EV.5.4.3
c. The voltage in the Tractive System must be Low Voltage T.9.1.2 in five seconds or less
d. The Motor(s) must spin free. Torque must not be applied to the Motor(s)
```

*... and 1 more rules*

---

## Query 8: Chassis

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Chassis`. Answer with only the rule numbers (i.e...

**Number of Rules Found:** 167

**Rules and Their Text:**

### V.3.2.4
```
The steering system must have positive steering stops that prevent the steering linkages from
locking up (the inversion of a four bar linkage at one of the pivots). The stops:
a. Must prevent the wheels and tires from contacting suspension, bodywork, or Chassis
during the track events
b. May be placed on the uprights or on the rack
```

### V.3.2.6
```
The steering rack must be mechanically attached to the Chassis F.5.14
```

### F.1.1
```
Chassis
The fabricated structural assembly that supports all functional vehicle systems.
This assembly may be a single fabricated structure, multiple fabricated structures or a
combination of composite and welded structures.
```

### F.1.3
```
Monocoque
A type of Chassis where loads are supported by the external panels
```

### F.1.12
```
Major Structure
The portion of the Chassis that lies inside the Primary Structure Envelope, excluding the Main
Hoop Bracing and the portion of the Main Hoop above a horizontal plane located at the top of
the Upper Side Impact Member or top of the Side Impact Zone.
```

### F.4.3.2
```
Primary Structure Laminate Testing
Teams must build new representative test panels for each ply schedule used in the regulated
regions of the new chassis as a flat panel and perform a 3 point bending test on these panels.
Refer to F.4.3.4
a. Test panels must:
• Measure one of the two options: 138 mm x 500 mm OR 275 mm x 500 mm
• Be supported by a span distance of 400 mm
• Have equal surface area for the top and bottom skin
• Have bare edges, without skin material
b. The SES must include:
• Data from the 3 point bending tests
• Pictures of the test samples
• A picture of the test sample and test setup showing a measurement documenting
the supported span distance used in the SES
c. Test panel results must be used to derive stiffness, yield strength, ultimate strength and
absorbed energy properties by the SES formula and limits for the purpose of calculating
laminate panels equivalency corresponding to Primary Structure regions of the chassis.
d. Test panels must use the thickest core associated with each skin layup.
Designs may use core thickness that is 50% - 100% of the test panel core thickness
associated with each skin layup.
e. Calculation of derived properties must use the part of test data where deflection is 50
mm or less
f. Calculation of absorbed energy must use the integral of force times displacement
```

### F.4.4.1
```
When specified, the Equivalence of the chassis must be calculated as a flat panel with the
same composition as the chassis about the neutral axis of the laminate.
```

### F.4.4.2
```
The curvature of the panel and geometric cross section of the chassis must be ignored for
these calculations.
```

### F.4.4.3
```
Calculations of Equivalence that do not reference this section F.4.4 may use the actual
geometry of the chassis.
```

### F.5
```
CHASSIS REQUIREMENTS
This section applies to all Chassis, regardless of material or construction
```

*... and 157 more rules*

---

## Query 9: Primary Structure

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Primary Structure`. Answer with only the rule nu...

**Number of Rules Found:** 38

**Rules and Their Text:**

### F.1.10
```
Primary Structure
The combination of the following components:
• Front Bulkhead and Front Bulkhead Support
• Front Hoop, Main Hoop, Roll Hoop Braces and Supports
• Side Impact Structure
• (EV Only) Tractive System Protection and Rear Impact Protection
• Any Frame Members, guides, or supports that transfer load from the Driver Restraint
System
```

### F.1.11
```
Primary Structure Envelope
A volume enclosed by multiple tangent planes, each of which follows the exact outline of the
Primary Structure Frame Members
```

### F.1.12
```
Major Structure
The portion of the Chassis that lies inside the Primary Structure Envelope, excluding the Main
Hoop Bracing and the portion of the Main Hoop above a horizontal plane located at the top of
the Upper Side Impact Member or top of the Side Impact Zone.
```

### F.1.13
```
Rollover Protection Envelope
The Primary Structure plus a plane from the top of the Main Hoop to the top of the Front
Hoop, plus a plane from the top of the Main Hoop to the rearmost Triangulated structural
tube, or monocoque equivalent.
* If there are no Triangulated Structural members aft of the Main Hoop, the Rollover
Protection Envelope ends at the rear plane of the Main Hoop
```

### F.2.1.2
```
The SES provides the means to:
a. Document the Primary Structure and show compliance with the Formula SAE Rules
b. Determine Equivalence to Formula SAE Rules using an accepted basis
```

### F.4.3.2
```
Primary Structure Laminate Testing
Teams must build new representative test panels for each ply schedule used in the regulated
regions of the new chassis as a flat panel and perform a 3 point bending test on these panels.
Refer to F.4.3.4
a. Test panels must:
• Measure one of the two options: 138 mm x 500 mm OR 275 mm x 500 mm
• Be supported by a span distance of 400 mm
• Have equal surface area for the top and bottom skin
• Have bare edges, without skin material
b. The SES must include:
• Data from the 3 point bending tests
• Pictures of the test samples
• A picture of the test sample and test setup showing a measurement documenting
the supported span distance used in the SES
c. Test panel results must be used to derive stiffness, yield strength, ultimate strength and
absorbed energy properties by the SES formula and limits for the purpose of calculating
laminate panels equivalency corresponding to Primary Structure regions of the chassis.
d. Test panels must use the thickest core associated with each skin layup.
Designs may use core thickness that is 50% - 100% of the test panel core thickness
associated with each skin layup.
e. Calculation of derived properties must use the part of test data where deflection is 50
mm or less
f. Calculation of absorbed energy must use the integral of force times displacement
```

### F.5.1
```
Primary Structure
```

### F.5.1.1
```
The Primary Structure must be constructed from one or a combination of the following:
• Steel Tubing and Material F.3.2 F.3.4
• Alternative Tubing Materials F.3.2 F.3.5
• Composite Material F.4
```

### F.5.2.3
```
If a bent tube (or member consisting of multiple tubes that are not in a line) is used anywhere
in the Primary Structure other than the Roll Hoops (see F.5.6.2), an additional tube must be
attached to support it.
a. The support tube attachment point must be at the position along the bent tube where it
deviates farthest from a straight line connecting both ends
b. The support tube must terminate at a node of the chassis
c. The support tube for any bent tube (other than the Upper Side Impact Member or
Shoulder Harness Mounting Bar) must be:
• The same diameter and thickness as the bent tube
• Angled no more than 30° from the plane of the bent tube
```

### F.5.4
```
Fasteners in Primary Structure
```

*... and 28 more rules*

---

## Query 10: Critical Fasteners/Critical Fastener

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Critical Fasteners/Critical Fastener`. Answer wi...

**Number of Rules Found:** 53

**Rules and Their Text:**

### V.3.1.4
```
Fasteners in the Suspension system are Critical Fasteners, see T.8.2
```

### V.3.2.8
```
Fasteners in the steering system are Critical Fasteners, see T.8.2
```

### F.5.4.2
```
Threaded fasteners used in Primary Structure are Critical Fasteners, see T.8.2
```

### F.5.12.1
```
When Roll Hoop Bracing is mechanically attached:
a. The threaded fasteners used to secure non permanent joints are Critical Fasteners, see
T.8.2. Additional requirements apply in F.5.12.5 and F.5.12.7
b. No spherical rod ends are allowed.
c. The attachment holes in the lugs, the attached bracing and the sleeves and tubes must
be a close fit with the pin or bolt.
```

### F.5.13.1
```
Where the braces are not welded to steel Frame Members, the braces must be securely
attached to the Frame using 8 mm or 5/16” minimum diameter Critical Fasteners, see T.8.2
```

### F.7.8.7
```
The Front Hoop Bracing, Main Hoop Bracing and Main Hoop Bracing Supports may use only
one 10 mm or 3/8” minimum diameter Critical Fasteners, see T.8.2 as an alternative to F.7.8.5
above if the bolt is on the centerline of the bracing tube to prevent loading the bolt in
bending, similar to the figure below.
```

### F.8.2.3
```
Attachment of the Anti Intrusion Plate directly to the Front Bulkhead must be documented in
the team’s SES submission. The accepted methods of attachment are:
a. Welding
• All weld lengths must be 25 mm or longer
• If interrupted, the weld/space ratio must be 1:1 or higher
b. Bolted joints
• Using no less than eight 8 mm or 5/16” minimum diameter Critical Fasteners, T.8.2.
• The distance between any two bolt centers must be 50 mm minimum.
• Each bolt attachment must have pullout, tearout and bending capabilities of 15 kN
c. Bonding
• The Front Bulkhead must have no openings
• The entire surface of the Anti Intrusion Plate must be bonded, with shear and peel
strength higher than 120 kN
d. Laminating
• The Anti Intrusion Plate must be in front of the outer skin of the Front Bulkhead
• The lamination must fully enclose the Anti Intrusion Plate and have shear capability
higher than 120 kN
```

### F.8.5.5
```
If the Impact Attenuator is attached by bolting:
a. Must have no less than eight 8 mm or 5/16” minimum diameter Critical Fasteners, T.8.2
b. The distance between any two bolt centers must be 50 mm minimum
c. Each bolt attachment must have pullout, tearout and bending capabilities of 15 kN
d. Must be bolted directly to the Primary Structure
```

### F.10.5.3
```
Any fasteners used to attach Accumulator Container(s) are Critical Fasteners, see T.8.2
```

### T.2.4.4
```
Attachment of tabs or brackets must meet the following:
a. Where brackets are fastened to the chassis, no less than two 6 mm or 1/4” minimum
diameter Critical Fasteners, see T.8.2 or stronger must be used to attach the bracket to
the chassis.
b. Where a single shear tab is welded to the chassis, the tab to tube welding must be on
both sides of the base of the tab.
Double shear attachments are preferred. Tabs and brackets for double shear mounts should
be welded on both sides.
```

*... and 43 more rules*

---

## Query 11: Envelope

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Envelope`. Answer with only the rule numbers (i....

**Number of Rules Found:** 14

**Rules and Their Text:**

### F.1.11
```
Primary Structure Envelope
A volume enclosed by multiple tangent planes, each of which follows the exact outline of the
Primary Structure Frame Members
```

### F.1.12
```
Major Structure
The portion of the Chassis that lies inside the Primary Structure Envelope, excluding the Main
Hoop Bracing and the portion of the Main Hoop above a horizontal plane located at the top of
the Upper Side Impact Member or top of the Side Impact Zone.
```

### F.1.13
```
Rollover Protection Envelope
The Primary Structure plus a plane from the top of the Main Hoop to the top of the Front
Hoop, plus a plane from the top of the Main Hoop to the rearmost Triangulated structural
tube, or monocoque equivalent.
* If there are no Triangulated Structural members aft of the Main Hoop, the Rollover
Protection Envelope ends at the rear plane of the Main Hoop
```

### F.1.14
```
Tire Surface Envelope
The volume enclosed by tangent lines between the Main Hoop and the outside edge of each
of the four tires.
```

### F.1.15
```
Component Envelope
The area that is inside a plane from the top of the Main Hoop to the top of the Front
Bulkhead, plus a plane from the top of the Main Hoop to the rearmost Triangulated structural
tube, or monocoque equivalent. * see note in step F.1.13 above
```

### F.5.11.1
```
Any item which meets all three of:
• Located outside the Component Envelope F.1.15
• Located above 350 mm from the ground
• Could load the Main Hoop, Main Hoop Brace, or Shoulder Harness Mounting during a
rollover
```

### F.11.1.3
```
Tractive System (EV.1.1) components including cables and wiring other than those in F.11.1.2
above must be contained inside one or both of:
• The Rollover Protection Envelope F.1.13
• Structure meeting F.5.16 Component Protection
```

### T.2.8.3
```
All material and structure of the Head Restraint must be inside one or both of:
a. Rollover Protection Envelope F.1.13
b. Head Restraint Protection (if used) F.5.10
```

### IC.1.2
```
Air Intake and Fuel System Location
All parts of the engine air system and fuel control, delivery and storage systems (including the
throttle or carburetor, and the complete air intake system, including the air cleaner and any
air boxes) must lie inside the Tire Surface Envelope F.1.14
```

### EV.5.9.5
```
The TSAL mounting location must:
a. Be near the Main Hoop at the highest point of the vehicle.
b. Be inside the Rollover Protection Envelope F.1.13
c. Be no lower than 150 mm from the highest point of the Main Hoop.
d. Not allow contact with the driver’s helmet in any circumstances.
e. Not be in proximity to other lights.
```

*... and 4 more rules*

---

## Query 12: Tube/Tubing/Tubes

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Tube/Tubing/Tubes`. Answer with only the rule nu...

**Number of Rules Found:** 194

**Rules and Their Text:**

### F.1.13
```
Rollover Protection Envelope
The Primary Structure plus a plane from the top of the Main Hoop to the top of the Front
Hoop, plus a plane from the top of the Main Hoop to the rearmost Triangulated structural
tube, or monocoque equivalent.
* If there are no Triangulated Structural members aft of the Main Hoop, the Rollover
Protection Envelope ends at the rear plane of the Main Hoop
```

### F.1.15
```
Component Envelope
The area that is inside a plane from the top of the Main Hoop to the top of the Front
Bulkhead, plus a plane from the top of the Main Hoop to the rearmost Triangulated structural
tube, or monocoque equivalent. * see note in step F.1.13 above
```

### F.1.17
```
Triangulation
An arrangement of Frame Members where all members and segments of members between
bends or nodes with Structural tubes form a structure composed entirely of triangles.
a. This is generally required between an upper member and a lower member, both of
which may have multiple segments requiring a diagonal to form multiple triangles.
b. This is also what is meant by “properly triangulated”.
```

### F.2.3.3
```
The properties of tubes and laminates may be combined to prove Equivalence.
For example, in a Side Impact Structure consisting of one tube per F.3.2.1.e and a laminate
panel, the panel only needs to be Equivalent to two Side Impact Tubes.
```

### F.3.4.3
```
Where Welded tubing reinforcements are required (such as inserts for bolt holes or material
to support suspension cutouts), Equivalence of the Welded tube and reinforcement must be
shown to the original Non Welded tube in the SES
```

### F.4.3.3
```
Comparison Test
Teams must make an equivalent test that will determine any compliance in the test rig and
establish an absorbed energy value of the baseline tubes.
a. The comparison test must use two Side Impact steel tubes (F.3.2.1.e)
b. The steel tubes must be tested to a minimum displacement of 19.0 mm
c. The calculation of absorbed energy must use the integral of force times displacement
from the initiation of load to a displacement of 19.0 mm
```

### F.4.3.4
```
Test Conduct
a. The Laminate test F.4.3.2 and the Comparison test F.4.3.2e must use the same fixture
b. The load applicator used to test any panel/tubes as required in this section F.4.3 must
be:
• Metallic
• Radius 50 mm
c. The load applicator must overhang the test piece to prevent edge loading
d. Any other material must not be placed between the load applicator and the items on test
```

### F.5.1.2
```
Any chassis design that combines the Tube Frame, Monocoque, tubing and/or composite
types must:
a. Meet all relevant requirements F.5.1.1
b. Show Equivalence F.2.3, as applicable
c. Any connections must meet F.5.4, F.5.5, F.7.8 as applicable, or Equivalent.
```

### F.5.2
```
Bent Tubes or Multiple Tubes
```

### F.5.2.1
```
The minimum radius of any bend, measured at the tube centerline, must be three or more
times the tube outside diameter (3 x OD).
```

*... and 184 more rules*

---

## Query 13: Material properties/material/materials

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Material properties/material/materials`. Answer ...

**Number of Rules Found:** 240

**Rules and Their Text:**

### F.3.5.2
```
If any Alternative Materials are used, the SES must contain:
a. Documentation of material type, (purchase receipt, shipping document or letter of
donation) and the material properties.
b. Calculations that show equivalent to or better than the minimum requirements for steel
tubing in the application as listed in F.3.4.1 for yield and ultimate strengths matching the
Non Welded Steel properties from F.3.4.2.a above in bending, buckling and tension, for
buckling modulus and for energy dissipation
c. Details of the manufacturing technique and process
```

### F.4.1.1
```
Documentation of material type, (purchase receipt, shipping document or letter of donation)
and the material properties.
```

### F.4.3.6
```
Additional Testing
When a laminate schedule(s) are NOT a Quasi-Isotropic Layup (F.4.2):
a. Results from the 3 point bending test will be assigned to the 0 layup direction.
b. The monocoque must have the tested layup direction normal to the cross sections used
for Equivalence in the SES, with allowance for taper of the monocoque normal to the
cross section.
c. All material properties in the weakest direction must be 50% or more of those in the
strongest direction as calculated by the SES.
```

### F.3.4.1
```
Rule text not found
```

### F.3.4.2
```
Properties for ANY steel material for calculations submitted in an SES must be:
a. Non Welded Properties for continuous material calculations:
Young’s Modulus (E) = 200 GPa (29,000 ksi)
Yield Strength (Sy) = 305 MPa (44.2 ksi)
Ultimate Strength (Su) = 365 MPa (52.9 ksi)
b. Welded Properties for discontinuous material such as joint calculations:
Yield Strength (Sy) = 180 MPa (26 ksi)
Ultimate Strength (Su) = 300 MPa (43.5 ksi)
```

### F.4.2
```
Quasi-Isotropic Layup
A layup with equal fiber strength and stiffness along any orientation in the plane of the layup.
a. When a layup has equal fiber properties and mass in the 0/90/+45/-45 directions, the
layup may be considered Quasi-Isotropic
```

### F.1.18
```
Nonflammable Material
Metal or a Non Metallic material which meets UL94-V0, FAR25 or approved equivalent
```

### F.2.5
```
Fabrication
Vehicles must be fabricated in accordance with the design, materials, and processes described
in the SES.
```

### F.3
```
TUBING AND MATERIAL
```

### F.3.4
```
Steel Tubing and Material
```

*... and 230 more rules*

---

## Query 14: External Items/External Item

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `External Items/External Item`. Answer with only ...

**Number of Rules Found:** 12

**Rules and Their Text:**

### F.5.11
```
External Items
```

### F.5.11.2
```
External Items must meet one of the two conditions:
a. Be attached at a Hoop to Brace node or a fully Triangulated structural node without the
ability to create a moment at the node
b. When not attached at a node as described above, then:
• Additional Structural bracing meeting F.3.2.1.o must be added to prevent bending
loads
• Additional calculations must be performed to show the member will not fail in
bending or shear, even if unbraced
```

### F.5.11.3
```
External Items should not point at the driver
```

### F.5.11.1
```
Any item which meets all three of:
• Located outside the Component Envelope F.1.15
• Located above 350 mm from the ground
• Could load the Main Hoop, Main Hoop Brace, or Shoulder Harness Mounting during a
rollover
```

### F.3.2.1
```
Rule text not found
```

### F.1.15
```
Component Envelope
The area that is inside a plane from the top of the Main Hoop to the top of the Front
Bulkhead, plus a plane from the top of the Main Hoop to the rearmost Triangulated structural
tube, or monocoque equivalent. * see note in step F.1.13 above
```

### F.5.11
```
External Items
```

### F.5.11.2
```
External Items must meet one of the two conditions:
a. Be attached at a Hoop to Brace node or a fully Triangulated structural node without the
ability to create a moment at the node
b. When not attached at a node as described above, then:
• Additional Structural bracing meeting F.3.2.1.o must be added to prevent bending
loads
• Additional calculations must be performed to show the member will not fail in
bending or shear, even if unbraced
```

### F.5.11.3
```
External Items should not point at the driver
```

### F.5.11.1
```
Any item which meets all three of:
• Located outside the Component Envelope F.1.15
• Located above 350 mm from the ground
• Could load the Main Hoop, Main Hoop Brace, or Shoulder Harness Mounting during a
rollover
```

*... and 2 more rules*

---

## Query 15: Impact Attenuator

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Impact Attenuator`. Answer with only the rule nu...

**Number of Rules Found:** 38

**Rules and Their Text:**

### F.1.9
```
Impact Attenuator
A deformable, energy absorbing device located forward of the Front Bulkhead.
```

### F.8.1.1
```
Forward of the Front Bulkhead there must be an Impact Attenuator with an Anti Intrusion
Plate between the Impact Attenuator and the Front Bulkhead.
```

### F.8.1.2
```
All methods of attachment of the Impact Attenuator to the Anti Intrusion Plate, and of the
Anti Intrusion Plate to the Front Bulkhead must provide sufficient load paths for transverse
and vertical loads if off-axis impacts occur.
```

### F.8.3.1
```
Composite Anti Intrusion Plates:
a. Must not fail in a frontal impact
b. Must withstand a minimum static load of 120 kN distributed over the 200 mm x 100 mm
minimum Impact Attenuator area
```

### F.8.4
```
Impact Attenuator - IA
```

### F.8.4.1
```
Teams must do one of:
• Use an approved Standard Impact Attenuator from the FSAE Online Website
• Build and test a Custom Impact Attenuator of their own design F.8.8
```

### F.8.4.2
```
The Custom Impact Attenuator must meet the following:
a. Length 200 mm or more, with its length oriented along the fore/aft axis of the Chassis.
b. Minimum height 100 mm (perpendicular to the ground) and minimum width 200 mm
(parallel to the ground) for a minimum distance of 200 mm forward of the Front
Bulkhead.
c. Segmented foam attenuators must have all segments bonded together to prevent sliding
or parallelogramming.
d. Honeycomb attenuators made of multiple segments must have a continuous panel
between each segment.
```

### F.8.4.3
```
If the outside profile of the Front Bulkhead is more than 400 mm x 350 mm, or the team uses
the Standard Honeycomb Impact Attenuator, and then one of the two must be met:
a. The Front Bulkhead must include an additional support that is a diagonal or X-brace that
meets F.3.2.1.b or Equivalent (integral or attached) for Monocoque bulkheads F.2.3.1
• The structure must go across the entire Front Bulkhead opening on the diagonal
• Attachment points at both ends must carry a minimum load of 30 kN in any
direction
b. Physical testing per F.8.8.6 and F.8.8.7 must be performed to prove that the Anti
Intrusion Plate does not permanently deflect more than 25 mm.
```

### F.8.5
```
Impact Attenuator Attachment
```

### F.8.5.1
```
The attachment of the Impact Attenuator to the Anti Intrusion Plate or Front Bulkhead must
be documented in the SES submission
```

*... and 28 more rules*

---

## Query 16: Accumulator

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Accumulator`. Answer with only the rule numbers ...

**Number of Rules Found:** 186

**Rules and Their Text:**

### F.7.8.8
```
Each Roll Hoop or Accumulator Container to Chassis attachment point must contain one of the
two:
a. A solid insert that is fully enclosed by both the inner and outer skin
b. Local elimination of any gap between inner and outer skin, with or without repeating
skin layups
```

### F.10
```
ACCUMULATOR CONTAINER (EV ONLY)
```

### F.10.1.1
```
All Accumulator Containers must be:
a. Designed to withstand forces from deceleration in all directions
b. Made from a Nonflammable Material ( F.1.18 )
```

### F.10.1.2
```
Design of the Accumulator Container must be documented in the SES.
Documentation includes materials used, drawings/images, fastener locations, cell/segment
weight and cell/segment position.
```

### F.10.1.3
```
The Accumulator Containers and mounting systems are subject to approval during SES review
and Technical Inspection
```

### F.10.1.4
```
If the Accumulator Container is not constructed from steel or aluminum, the material
properties should be established at a temperature of 60°C
```

### F.10.3.1
```
Walls
a. Construction of Internal walls (vertical or horizontal) separating cells and/or segments
must meet F.10.2.2
b. Internal vertical walls separating cells and/or segments:
• Must have minimum height of the full height of the Accumulator Segments
• Should extend to the lid above any segment
c. Fastened connections between the floor and any vertical wall of each Section must have
minimum of two fasteners
d. Removable horizontal interior walls must be fastened with a minimum of one fastener
for each external vertical wall per section
Folding or bending plate material to create flanges or to eliminate joints between walls is
recommended.
```

### F.10.3.2
```
Sections
a. Internal vertical walls divide the Accumulator Container into “Sections”
b. A maximum of 12 kg is allowed in any Section
c. Fastened connections between vertical walls around Sections containing 8kg or less must
have a minimum of two fasteners
d. Fastened connections between vertical walls around sections containing between 8 kg
and 12 kg must have a minimum of three fasteners
```

### F.10.4.1
```
The Accumulator Container(s) exterior or interior walls may contain holes or openings, see
EV.4.3.4
```

### F.10.5.1
```
Attachment of the Accumulator Container must be documented in the SES
```

*... and 176 more rules*

---

## Query 17: Firewall

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Firewall`. Answer with only the rule numbers (i....

**Number of Rules Found:** 21

**Rules and Their Text:**

### F.6.5.3
```
The Shoulder Harness Mounting Bar should be loaded only by the Shoulder Harness
The Head Restraint, Firewall, driver’s seat and light bodywork may attach to the mounting bar
```

### F.10.4.4
```
Holes and Openings for airflow:
a. Must be round. Slots are prohibited
b. Should be maximum 10 mm diameter
c. Must not have line of sight to the driver, with the Firewall installed or removed
```

### T.1.1.4
```
During this test:
a. The steering wheel, steering column, seat and all padding may be removed
b. The shifter, shift mechanism, or clutch mechanism must not be removed unless it is
integral with the steering wheel and is removed with the steering wheel
c. The firewall must not be moved or removed
d. Cables, wires, hoses, tubes, etc. must not block movement of the template
During inspection, the steering column, for practical purposes, will not be removed. The
template may be maneuvered around the steering column, but not any fixed supports.
For ease of use, the template may contain a slot at the front center that the steering column
may pass through.
mm
57
mm
004
mm
001
mm
053
```

### T.1.6.2
```
Insulation may be external to the cockpit or incorporated with the Driver’s Seat or Firewall.
```

### T.1.7.2
```
The Floor Closeout must extend from the foot area to the firewall
```

### T.1.8
```
Firewall(s)
```

### T.1.8.1
```
Requirement
A Firewall(s) must separate the driver compartment and any portion of the Driver Harness
from:
a. All components of the Fuel System, the engine oil, the liquid cooling systems, any lithium
batteries
b. (EV only) All Tractive System components other than Outboard Wheel Motors EV.4.1.3
where mounted at the wheels or on the front control arms
```

### T.1.8.2
```
Construction
Any Firewall must:
a. Be a non permeable surface made from a rigid, Nonflammable Material
b. Seal completely against the passage of fluids (the Firewall itself, edges, any pass throughs
and Floor Closeout)
c. Be rigidly mounted
```

### T.1.8.3
```
Positioning
The Firewall must extend sufficiently far upwards and/or rearwards and/or sideways where
any point on the drivers body less than 100 mm above the bottom of the helmet of the tallest
driver must not be in direct line of sight with any part given in T.1.8.1 above
```

### T.1.8.4
```
Details
a. Firewalls composed of multiple panels must overlap and be sealed at the joints
Sealing between firewalls must not be a stressed part of the Firewall
b. Grommets must be used to seal any pass through for wiring, cables, etc
c. Any seals or adhesives used with the Firewall must be rated for the application
environment
```

*... and 11 more rules*

---

## Query 18: Powertrain

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Powertrain`. Answer with only the rule numbers (...

**Number of Rules Found:** 43

**Rules and Their Text:**

### T.1.4.1
```
Accelerator Pedal
a. An Accelerator Pedal must control the Powertrain output
b. Pedal Travel is the percent of travel from a fully released position to a fully applied
position. 0% is fully released and 100% is fully applied.
c. The Accelerator Pedal must:
• Return to 0% Pedal Travel when not pushed
• Have a positive stop to prevent any cable, actuation system or sensor from damage
or overstress
```

### T.5
```
POWERTRAIN
```

### T.5.6.1
```
The vehicle must have separate containers (catch cans) to retain fluids from any vents from
the powertrain systems.
```

### IC.1.1.2
```
Hybrid powertrains, such as those using electric motors running off stored energy, are
prohibited.
```

### EV.3.3.3
```
The powertrain must not regenerate energy when vehicle speed is between 0 and 5 km/hr
```

### IN.14.2.3
```
Once the vehicle receives Inspection Approval, the ONLY modifications permitted to the
vehicle are the following:
• Adjustment of belts, chains and clutches
• Adjustment of brake bias
• Adjustment to engine / powertrain operating parameters, including fuel mixture and
ignition timing, and any software calibration changes
• Adjustment of the suspension
• Changing springs, sway bars and shims in the suspension
• Adjustment of Tire Pressure, subject to V.4.3.4
• Adjustment of wing or wing element(s) angle, but not the location T.7.1
• Replenishment of fluids
• Replacement of worn tires or brake pads. Replacement tires and brake pads must be
identical in material/composition/size to those presented and approved at Technical
Inspection.
• Changing of wheels and tires for weather conditions D.6
• Recharging Low Voltage batteries
• Recharging High Voltage Accumulators
```

### D.2.3
```
Powertrain Operation
In the paddock, (IC) Engines may be run or (EV) Tractive System may be Active if all three:
a. The vehicle has passed Technical Inspection up to and including the Tilt Test OR a
Technical Inspector gives permission
b. The vehicle is supported on a stand
c. The drive wheels are minimum 10 cm off the ground, OR the drive wheels are removed
```

### T.5.1
```
Transmission and Drive
Any transmission and drivetrain may be used.
```

### T.5.2
```
Drivetrain Shields and Guards
```

### T.5.2.1
```
Exposed high speed final drivetrain equipment such as Continuously Variable Transmissions
(CVTs), sprockets, gears, pulleys, torque converters, clutches, belt drives, clutch drives and
electric motors, must be fitted with scatter shields intended to contain drivetrain parts in case
of radial failure
```

*... and 33 more rules*

---

## Query 19: Catch Cans

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Catch Cans`. Answer with only the rule numbers (...

**Number of Rules Found:** 6

**Rules and Their Text:**

### T.5.6
```
Catch Cans
```

### T.5.6.1
```
The vehicle must have separate containers (catch cans) to retain fluids from any vents from
the powertrain systems.
```

### T.5.6.2
```
Catch cans must be:
a. Capable of containing boiling water without deformation
b. Located rearwards of the Firewall below the driver’s shoulder level
c. Positively retained, using no tie wraps or tape
```

### T.5.6.3
```
Catch cans for the engine coolant system and engine lubrication system must have a minimum
capacity of 10% of the fluid being contained or 0.9 liter, whichever is higher
```

### T.5.6.4
```
Catch cans for any vent on other systems containing liquid lubricant or coolant, including a
differential, gearbox, or electric motor, must have a minimum capacity of 10% of the fluid
being contained or 0.5 liter, whichever is higher
```

### T.5.6.5
```
Any catch can on the cooling system must vent through a hose with a minimum internal
diameter of 3 mm down to the bottom levels of the Chassis.
```

---

## Query 20: Thermal Protection

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Thermal Protection`. Answer with only the rule n...

**Number of Rules Found:** 5

**Rules and Their Text:**

### T.1.6
```
Thermal Protection
```

### T.6.1.6
```
Cylinder Material – gas cylinders/tanks in a position 150 mm or less from an exhaust system
must meet one of the two:
• Made from metal
• Meet the thermal protection requirements of T.1.6.3
```

### T.1.6.1
```
When seated in the normal driving position, sufficient heat insulation must be provided to
ensure that the driver will not contact any metal or other materials which may become heated
to a surface temperature above 60°C.
```

### T.1.6.2
```
Insulation may be external to the cockpit or incorporated with the Driver’s Seat or Firewall.
```

### T.1.6.3
```
The design must address all three types of heat transfer between the heat source (examples
include but are not limited to: exhaust pipe, coolant hose/tube, Accumulator Container) and
the panel that the driver could contact (seat or floor):
a. Conduction Isolation by one of the following:
• No direct contact between the heat source and the panel
• A heat resistant, conduction isolation material with a minimum thickness of 8 mm
between the heat source and the panel
b. Convection Isolation by a minimum air gap of 25 mm between the heat source and the
panel
c. Radiation Isolation by one of the following:
• A solid metal heat shield with a minimum thickness of 0.4 mm
• Reflective foil or tape when combined with conduction insulation
```

---

## Query 21: Scatter Shields

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Scatter Shields`. Answer with only the rule numb...

**Number of Rules Found:** 8

**Rules and Their Text:**

### T.3.1.8
```
The Brake System must be protected with scatter shields from failure of the drive train (see
T.5.2) or from minor collisions.
```

### T.5.2.1
```
Exposed high speed final drivetrain equipment such as Continuously Variable Transmissions
(CVTs), sprockets, gears, pulleys, torque converters, clutches, belt drives, clutch drives and
electric motors, must be fitted with scatter shields intended to contain drivetrain parts in case
of radial failure
```

### T.5.2.5
```
Scatter shields may be composed of multiple pieces. Any gaps must be small (< 3 mm)
```

### T.5.2.7
```
Chain Drive - Scatter shields for chains must:
a. Be made of 2.66 mm (0.105 inch) minimum thickness steel (no alternatives are allowed)
b. Have a minimum width equal to three times the width of the chain
c. Be centered on the center line of the chain
d. Stay aligned with the chain under all conditions
```

### T.5.2.8
```
Non-metallic Belt Drive - Scatter shields for belts must:
a. Be made from 3.0 mm minimum thickness aluminum alloy 6061-T6
b. Have a minimum width that is equal to 1.7 times the width of the belt.
c. Be centered on the center line of the belt
d. Stay aligned with the belt under all conditions
```

### T.5.2.9
```
Attachment Fasteners - All fasteners attaching scatter shields and guards must be 6 mm or
1/4” minimum diameter Critical Fasteners, see T.8.2
```

### T.5.2
```
Drivetrain Shields and Guards
```

### T.8.2
```
Critical Fastener Requirements
```

---

## Query 22: Coolant

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Coolant`. Answer with only the rule numbers (i.e...

**Number of Rules Found:** 8

**Rules and Their Text:**

### T.1.6.3
```
The design must address all three types of heat transfer between the heat source (examples
include but are not limited to: exhaust pipe, coolant hose/tube, Accumulator Container) and
the panel that the driver could contact (seat or floor):
a. Conduction Isolation by one of the following:
• No direct contact between the heat source and the panel
• A heat resistant, conduction isolation material with a minimum thickness of 8 mm
between the heat source and the panel
b. Convection Isolation by a minimum air gap of 25 mm between the heat source and the
panel
c. Radiation Isolation by one of the following:
• A solid metal heat shield with a minimum thickness of 0.4 mm
• Reflective foil or tape when combined with conduction insulation
```

### T.5.4
```
Coolant Fluid
```

### T.5.4.2
```
Liquid coolant for electric motors, Accumulators or HV electronics must be one of:
• plain water with no additives
• oil
```

### T.5.4.3
```
(EV only) Liquid coolant must not directly touch the cells in the Accumulator
```

### T.5.6.3
```
Catch cans for the engine coolant system and engine lubrication system must have a minimum
capacity of 10% of the fluid being contained or 0.9 liter, whichever is higher
```

### T.5.6.4
```
Catch cans for any vent on other systems containing liquid lubricant or coolant, including a
differential, gearbox, or electric motor, must have a minimum capacity of 10% of the fluid
being contained or 0.5 liter, whichever is higher
```

### IC.2.5.1
```
The intake air may be cooled with an intercooler (a charge air cooler).
a. It must be located downstream of the throttle body
b. Only ambient air may be used to remove heat from the intercooler system
c. Air to air and water to air intercoolers are permitted
d. The coolant of a water to air intercooler system must meet T.5.4.1
```

### T.5.4.1
```
Water cooled engines must use only plain water with no additives of any kind
```

---

## Query 23: Butt Joints/Butt Joint

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Butt Joints/Butt Joint`. Answer with only the ru...

**Number of Rules Found:** 5

**Rules and Their Text:**

### F.5.12.6
```
For Sleeved Butt Joints, the sleeve must:
a. Have a minimum length of 75 mm; 37.5 mm to each side of the joint
b. Be external to the base tubes, with a close fit around the base tubes.
c. Have a wall thickness of 2.0 mm or more
```

### F.5.12.2
```
Any non permanent joint at the end(s) must be a Double Lug Joint or a Sleeved Butt Joint
```

### F.5.12.6
```
For Sleeved Butt Joints, the sleeve must:
a. Have a minimum length of 75 mm; 37.5 mm to each side of the joint
b. Be external to the base tubes, with a close fit around the base tubes.
c. Have a wall thickness of 2.0 mm or more
```

### F.5.12.7
```
In a Sleeved Butt Joint, the bolts must be 6 mm Metric Grade 9.8 or 1/4 in SAE Grade 8
minimum diameter and grade. See F.5.12.1 above
```

### F.5.12.1
```
When Roll Hoop Bracing is mechanically attached:
a. The threaded fasteners used to secure non permanent joints are Critical Fasteners, see
T.8.2. Additional requirements apply in F.5.12.5 and F.5.12.7
b. No spherical rod ends are allowed.
c. The attachment holes in the lugs, the attached bracing and the sleeves and tubes must
be a close fit with the pin or bolt.
```

---

## Query 24: Inertia Switch

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Inertia Switch`. Answer with only the rule numbe...

**Number of Rules Found:** 18

**Rules and Their Text:**

### T.9.4
```
Inertia Switch
```

### T.9.4.1
```
Inertia Switch Requirement
• (EV) Must have an Inertia Switch
• (IC) Should have an Inertia Switch
```

### T.9.4.2
```
The Inertia Switch must be:
a. A Sensata Resettable Crash Sensor or equivalent
b. Mechanically and rigidly attached to the vehicle
c. Removable to test functionality
```

### T.9.4.3
```
Inertia Switch operation:
a. Must trigger due to a longitudinal impact load which decelerates the vehicle at between
8 g and 11 g depending on the duration of the deceleration (refer to spec sheet of the
Sensata device)
b. Must Open the Shutdown Circuit IC.9.2.2 / EV.7.2.2 if triggered
c. Must latch until manually reset
d. May be reset by the driver from inside the driver's cell
```

### IC.9.1.1
```
The Shutdown Circuit consists of the following components:
a. Primary Master Switch IC.9.3
b. Cockpit Main Switch IC.9.4
c. (ETC Only) Brake System Plausibility Device (BSPD) IC.4.8
d. Brake Overtravel Switch (BOTS) T.3.3
e. Inertia Switch (if used) T.9.4
```

### EV.7.1.1
```
The Shutdown Circuit consists of the following components, connected in series:
a. Accumulator Management System (AMS) EV.7.3
b. Insulation Monitoring Device (IMD) EV.7.6
c. Brake System Plausibility Device (BSPD) EV.7.7
d. Interlocks (as required) EV.7.8
e. Master Switches (GLVMS, TSMS) EV.7.9
f. Shutdown Buttons EV.7.10
g. Brake Over Travel Switch (BOTS) T.3.3
h. Inertia Switch T.9.4
```

### IC.9.2.2
```
When the Shutdown Circuit Opens, it must:
a. Stop the engine
b. Disconnect power to the:
• Fuel Pump(s)
• Ignition
• (ETC only) Electronic Throttle IC.4.1.1
```

### EV.7.2.2
```
When the Shutdown Circuit Opens:
a. The Tractive System must Shutdown
b. All Accumulator current flow must stop immediately EV.5.4.3
c. The voltage in the Tractive System must be Low Voltage T.9.1.2 in five seconds or less
d. The Motor(s) must spin free. Torque must not be applied to the Motor(s)
```

### IC.9.3
```
Primary Master Switch
```

### IC.9.4
```
Cockpit Main Switch
```

*... and 8 more rules*

---

## Query 25: Transponder

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Transponder`. Answer with only the rule numbers ...

**Number of Rules Found:** 3

**Rules and Their Text:**

### VE.1.5
```
Transponder / RFID Tag
```

### VE.1.5.1
```
Each vehicle must have a functional, properly mounted transponder and/or RFID tag of the
specified type(s)
```

### VE.1.5.2
```
Refer to the Rules FAQ on the FSAE Online website for transponder and RFID tag information
and mounting details
```

---

## Query 26: Brake Over Travel Switch/BOTS

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Brake Over Travel Switch/BOTS`. Answer with only...

**Number of Rules Found:** 40

**Rules and Their Text:**

### T.3.3
```
Brake Over Travel Switch - BOTS
```

### T.3.3.1
```
The vehicle must have a Brake Over Travel Switch (BOTS). Brake pedal travel exceeding the
normal range will actuate the switch
```

### EV.7.1.1
```
The Shutdown Circuit consists of the following components, connected in series:
a. Accumulator Management System (AMS) EV.7.3
b. Insulation Monitoring Device (IMD) EV.7.6
c. Brake System Plausibility Device (BSPD) EV.7.7
d. Interlocks (as required) EV.7.8
e. Master Switches (GLVMS, TSMS) EV.7.9
f. Shutdown Buttons EV.7.10
g. Brake Over Travel Switch (BOTS) T.3.3
h. Inertia Switch T.9.4
```

### T.3.3.2
```
The BOTS must be a mechanical single pole, single throw (commonly known as a two position)
switch (push-pull or flip type).
```

### T.3.3.3
```
Operation of the BOTS to the OFF position must Open the Shutdown Circuit IC.9.2.2 / EV.7.2.2
```

### T.3.3.4
```
Repeated operation of the switch must not reset or restore power
```

### T.3.3.5
```
The driver must not be able to reset the BOTS.
```

### T.3.3.6
```
The BOTS must be implemented with analog components, and not using programmable logic
controllers, engine control units, or similar functioning digital controllers.
```

### EV.7.3
```
Accumulator Management System - AMS
```

### EV.7.6
```
Insulation Monitoring Device - IMD
```

*... and 30 more rules*

---

## Query 27: Wiring

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Wiring`. Answer with only the rule numbers (i.e....

**Number of Rules Found:** 25

**Rules and Their Text:**

### F.11.1.3
```
Tractive System (EV.1.1) components including cables and wiring other than those in F.11.1.2
above must be contained inside one or both of:
• The Rollover Protection Envelope F.1.13
• Structure meeting F.5.16 Component Protection
```

### T.1.8.4
```
Details
a. Firewalls composed of multiple panels must overlap and be sealed at the joints
Sealing between firewalls must not be a stressed part of the Firewall
b. Grommets must be used to seal any pass through for wiring, cables, etc
c. Any seals or adhesives used with the Firewall must be rated for the application
environment
```

### T.4.2.9
```
Any failure of the APPS or APPS wiring must be detectable by the controller and must be
treated like an Implausibility, see T.4.2.4 above
```

### T.4.3.3
```
The BSE or switch signals must be sent directly to a controller using an analogue signal or via a
digital data transmission bus such as CAN or FlexRay
Any failure of the BSE or BSE wiring that persists more than 100 msec must be detectable by
the controller and treated like an implausibility and power to the (IC) electronic throttle / (EV)
Motor(s) must be immediately stopped completely.
(EV only) It is not necessary to completely deactivate the Tractive System, the motor
controller(s) stopping power to the motor(s) is sufficient.
```

### T.8.3.2
```
Examples of acceptable Positive Locking Mechanisms include, but are not limited to:
a. Correctly installed safety wiring
b. Cotter pins
c. Nylon lock nuts (where temperature does not exceed 80°C)
d. Prevailing torque lock nuts
Lock washers, bolts with nylon patches and thread locking compounds (Loctite®), DO NOT
meet the positive locking requirement.
```

### IC.4.4.7
```
The TPS signals must be sent directly to the throttle controller using an analogue signal or via
a digital data transmission bus such as CAN or FlexRay. Any failure of the TPSs or TPS wiring
must be detectable by the controller and must be treated like Implausibility.
```

### EV.4.1.3
```
If used, Outboard Wheel Motors, where the motor, attendant cables and wiring do not meet
F.11.1.3, must:
a. Include an Interlock EV.7.8
This Interlock(s) must Open the Shutdown Circuit EV.7.2.2 before failure of the Tractive
System wiring when the wiring is damaged or the Wheel/Motor assembly is damaged or
knocked off the vehicle.
b. Reduce the length of the portions of wiring and other connections that do not meet
F.11.1.3 to the extent possible
```

### EV.4.3.4
```
The Accumulator Container(s) may contain Holes or Openings
a. Only the wiring harness, ventilation, cooling and fasteners may pass through holes in the
Accumulator Container(s)
b. Holes and Openings in the Accumulator Container must meet F.10.4
c. External holes must meet EV.6.1
```

### EV.6.3
```
Wiring
```

### EV.6.3.2
```
All Tractive System wiring must:
a. Be marked with wire gauge, temperature rating and insulation voltage rating.
A serial number or a norm printed on the wire is sufficient if this serial number or norm is
clearly bound to the wire characteristics for example by a data sheet.
b. Have temperature rating more than or equal to 90°C
```

*... and 15 more rules*

---

## Query 28: Grounded Low Voltage/GLV

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Grounded Low Voltage/GLV`. Answer with only the ...

**Number of Rules Found:** 52

**Rules and Their Text:**

### EV.1.2
```
Grounded Low Voltage - GLV
Every electrical part that is not part of the Tractive System
```

### EV.4.4
```
Grounded Low Voltage System
```

### EV.6.6.6
```
If conductor ampacity is reduced below the ampacity of the upstream Overcurrent Protection,
the reduced conductor longer than 150 mm must have additional Overcurrent Protection.
This additional Overcurrent Protection must be:
a. 150 mm or less from the source end of the reduced conductor
b. On both positive and negative conductors in the Tractive System
c. On the positive conductor in the Grounded Low Voltage System
```

### EV.7.9.2
```
The Grounded Low Voltage Master Switch (GLVMS) must:
a. Completely stop all power to the GLV System EV.4.4
b. Be in the center of a completely red circular area of > 50 mm in diameter
c. Be labeled “LV”
```

### EV.4.4.1
```
The GLV System must be:
a. A Low Voltage system that is Grounded to the Chassis
b. Able to operate with Accumulator removed from the vehicle
```

### EV.4.4.2
```
The GLV System must include a Master Switch, see EV.7.9.1
```

### EV.4.4.3
```
A GLV Measuring Point (GLVMP) must be installed which is:
a. Connected to GLV System Ground
b. Next to the TSMP EV.5.8
c. 4 mm shrouded banana jack
d. Color: Black
e. Marked “GND”
```

### EV.4.4.4
```
Low Voltage Batteries must meet T.9.2
```

### EV.7.9.1
```
Each vehicle must have two Master Switches that must:
a. Meet T.9.3 for Configuration and Location
b. Be direct acting, not act through a relay or logic
```

### EV.5.8
```
Tractive System Measuring Points - TSMP
```

*... and 42 more rules*

---

## Query 29: Grounding

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Grounding`. Answer with only the rule numbers (i...

**Number of Rules Found:** 6

**Rules and Their Text:**

### T.1.9.2
```
Tractive System Firewalls must be:
a. Made of aluminum
b. Grounded, refer to EV.6.7 Grounding
```

### EV.6.7
```
Grounding
```

### EV.6.7.1
```
Grounding is required for:
a. Parts of the vehicle which are 100 mm or less from any Tractive System component
b. The Tractive System Firewall T.1.9
```

### EV.6.7.2
```
Grounded parts of the vehicle must have a resistance to GLV System Ground less than the
values specified below.
a. Electrically conductive parts 300 mOhms (measured with a current of 1 A)
Examples: parts made of steel, (anodized) aluminum, any other metal parts
b. Parts which may become electrically conductive 5 Ohm
Example: carbon fiber parts
Carbon fiber parts may need special measures such as using copper mesh or similar to
keep the ground resistance below 5 Ohms.
```

### EV.6.7.3
```
Electrical conductivity of any part may be tested by checking any point which is likely to be
conductive.
Where no convenient conductive point is available, an area of coating may be removed.
```

### T.1.9
```
Tractive System Firewalls (EV Only)
```

---

## Query 30: Lighting/Light/Lights

**Original Query:** We are a student engineering team designing a vehicle for the FSAE competition. Attached is the FSAE rules document. Please list all rules relevant to `Lighting/Light/Lights`. Answer with only the rul...

**Number of Rules Found:** 44

**Rules and Their Text:**

### IC.5.4.6
```
The sight tube and fuel level line must be clearly visible to two individuals (one to fill the tank,
the other to visually verify fill) without the need of assistance (artificial lighting, magnifiers,
etc) or the need to remove any parts (body panels, etc).
```

### F.6.5.3
```
The Shoulder Harness Mounting Bar should be loaded only by the Shoulder Harness
The Head Restraint, Firewall, driver’s seat and light bodywork may attach to the mounting bar
```

### F.8.6.1
```
The only items allowed forward of the Anti Intrusion Plate in front view are the Impact
Attenuator, fastener heads, and light bodywork / nosecones
Fasteners should be oriented with the nuts rearwards
```

### F.8.7.1
```
The combination of the Impact Attenuator assembly and the force to crush or detach all other
items forward of the Anti Intrusion plate must not exceed the peak deceleration specified in
F.8.8.2
Ignore light bodywork, light nosecones, and outboard wheel assemblies
```

### T.2.7.1
```
The Anti-Submarine Belt of a 5 point harness must be mounted with the mounting point in
line with or slightly forward of the driver’s Chest to Groin Line with an Anti-Submarine Belt
Side View Angle no more than 20°
```

### T.3.4
```
Brake Light
```

### T.3.4.1
```
The vehicle must have a Brake Light that is clearly visible from the rear in very bright sunlight.
```

### T.3.4.2
```
The Brake Light must be:
a. Red in color on a Black background
b. Rectangular, triangular or near round shape with a minimum shining surface of 15 cm2
c. Mounted between the wheel centerline and driver’s shoulder level vertically and
approximately on vehicle centerline laterally.
```

### T.3.4.3
```
When LED lights are used without a diffuser, they must not be more than 20 mm apart.
```

### IC.5.4.6
```
The sight tube and fuel level line must be clearly visible to two individuals (one to fill the tank,
the other to visually verify fill) without the need of assistance (artificial lighting, magnifiers,
etc) or the need to remove any parts (body panels, etc).
```

*... and 34 more rules*

---

