// attacker.csc - position-falsification attacker (constant position offset).
// Broadcasts P#id#(lon+off)#lat; off=0.001 deg lon is about 80-110 m depending on latitude.
// Change off to test detection limits; set mode=1 for a random offset each beacon.
atget id id
getpos2 x y
set off 0.001
set mode 0
led 1 2
loop
set fx x+off
if (mode==1)
randb r -100 100
set fx x+(off*r/100)
end
data p "P" id fx y
send p *
delay 1000
