// attacker.csc (v1, tested in CupCarbon 8.3) - position-falsification attacker (LED blue, 3).
// Beacons P#id#lon'#lat' where the claimed position = true position + offset (metres).
//   mode 0: constant offset of `off` metres to the east
//   mode 1: random offset, uniform in [-off, off] metres on each axis, new each beacon
//   mode 2: slow drift ("plausible trajectory"): offset grows by `rate` m per beacon up to `off`
// Offsets are converted to degrees with 111320*cos(lat) m/deg (lon) and 110574 m/deg (lat).
atget id id
set off 100
set mode 2
set rate 2
getpos2 x y
// --- mobility (D scenario): drive east along the road at v m/s (non-blocking move) ---
randb v 10 10
set tl x+0.03
move tl y 0 v
set la y/57.29577951
math cos cl la
set kx 111320*cl
set kr 1
if (off>0)
set kr 100/off
end
set ox 0
set oy 0
led 1 3
loop
getpos2 x y
if (mode==0)
set ox off
end
if (mode==1)
randb r -100 100
set ox r/kr
randb r -100 100
set oy r/kr
end
if (mode==2)
set ox ox+rate
if (ox>off)
set ox off
end
end
set fx x+(ox/kx)
set fy y+(oy/110574)
data p "P" id fx fy
send p *
time tt
printfile "B " tt " " id " " ox " " oy
read m
while (m!="")
read m
end
delay 1000
