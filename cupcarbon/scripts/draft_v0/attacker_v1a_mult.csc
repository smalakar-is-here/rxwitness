// attacker.csc (v1, tested in CupCarbon 8.3) - position-falsification attacker.
// Beacons P#id#lon'#lat' where the claimed position = true position + offset.
//   mode 0: constant offset of `off` metres to the east
//   mode 1: random offset, uniform in [-off, off] metres on each axis, new each beacon
//   mode 2: slow drift ("plausible trajectory"): offset grows by `rate` m per beacon up to `off`
atget id id
set off 50
set mode 0
set rate 2
getpos2 x y
set la y*0.0174532925
math cos cl la
set kx 111320*cl
set n 0
led 1 3
loop
getpos2 x y
set ox off
set oy 0
if (mode==1)
randb r -100 100
set ox off*r/100
randb r -100 100
set oy off*r/100
end
if (mode==2)
inc n
set ox n*rate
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
delay 1000
