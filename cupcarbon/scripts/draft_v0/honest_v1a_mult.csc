// honest.csc (v1, tested in CupCarbon 8.3) - honest vehicle/RSU node.
// Beacons its TRUE position (P#id#lon#lat) about once per second and checks every
// neighbour's claim: radio-measured distance (distance cmd, metres) vs the distance
// implied by the claimed position. |dm - dc| > thr  -> suspect: node marked, link
// highlighted (LED red = 2), one accusation A#myid#suspect broadcast per suspect. Accusations are
// counted per suspect; kv distinct accusers -> CONFIRMED (non-detecting nodes turn
// orange = 5, i.e. they learned about the attacker only from their neighbours).
atget id id
set thr 30
set sig 0
set kv 2
getpos2 x y
set la y*0.0174532925
math cos cl la
set kx 111320*cl
vec acd 100
vec acc 100
set me 0
for i 0 100
vset 0 acd i
vset 0 acc i
end
set k 0
loop
inc k
if (k>=10)
getpos2 x y
data p "P" id x y
send p *
set k 0
end
read m
if (m!="")
rdata m t rid cx cy
if (t=="P")
getpos2 x y
distance dm rid
rgauss g
set dm dm+(g*sig)
set dx (cx-x)*kx
set dy (cy-y)*110574
set dc (dx*dx)+(dy*dy)
math sqrt dc dc
set e dm-dc
math abs e e
time tt
if (e>thr)
set me 1
led 1 2
edge 1 rid
printfile "R " tt " " id " " rid " " dm " " dc " " e " SUSPECT"
vget f acd rid
if (f==0)
vset 1 acd rid
data a "A" id rid
send a *
cprint "S" id " SUSPECTS S" rid " err=" e "m"
end
else
printfile "R " tt " " id " " rid " " dm " " dc " " e " OK"
end
end
if (t=="A")
vget c acc cx
inc c
vset c acc cx
time tt
printfile "V " tt " " id " " cx " " rid " " c
if (c==kv)
cprint "S" id " CONFIRMS S" cx " (" c " accusers)"
if (me==0)
led 1 5
end
end
end
end
delay 100
