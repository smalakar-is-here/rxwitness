// honest.csc - honest node: beacons its TRUE position and verifies neighbours' claims.
// Beacon format: P#id#lon#lat
// Check: radio-measured distance vs distance implied by the claimed position.
// Mismatch > thr metres -> suspect: LED red, accusation A#myid#suspect broadcast.
atget id id
getpos2 x y
set thr 30
set la y*3.14159265/180
math cos cl la
set k 0
loop
inc k
if (k>=20)
data p "P" id x y
send p *
set k 0
end
read m
if (m!="")
rdata m t rid cx cy
if (t=="P")
distance dm rid
set dx (cx-x)*111320*cl
set dy (cy-y)*110574
set dc dx*dx+dy*dy
math sqrt dc dc
set e dm-dc
math abs e e
if (e>thr)
led 1 4
data a "A" id rid
send a *
cprint "S" id " suspects S" rid " err=" e "m"
else
cprint "S" id " ok S" rid " err=" e "m"
end
end
if (t=="A")
cprint "S" id " heard accusation of S" cx " from S" rid
end
end
delay 50
