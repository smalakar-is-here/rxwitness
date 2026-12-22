// honest.csc (v1, tested in CupCarbon 8.3) - honest vehicle/RSU node.
// Beacons its TRUE position (P#id#lon#lat) about once per second and checks every
// neighbour's claim: radio-measured distance dm (`distance`, metres) vs the distance dc
// between its own position and the CLAIMED one (`cdistance`, same metric).
// |dm - dc| > thr -> suspect: LED red (2), link to the suspect highlighted, and ONE
// accusation A#myid#suspect broadcast per suspect. Accusations are counted per suspect;
// kv accusers -> CONFIRMED; a node that confirmed without detecting itself turns orange (5).
// All queued messages are processed every 100 ms tick (no backlog -> no stale claims).
// sig > 0 adds Gaussian ranging noise N(0, sig^2) to dm.
// Note: `*` and `math` print debug values to the CupCarbon console, so the hot path
// uses only + - / and cdistance.
atget id id
set thr 30
set sig 0
set kv 2
set isg 0
if (sig>0)
set isg 1/sig
end
getpos2 x y
// --- mobility (D scenario): drive east along the road at v m/s (non-blocking move) ---
randb v 9 11
set tl x+0.03
move tl y 0 v
vec acd 100
vec acc 100
for i 0 100
vset 0 acd i
vset 0 acc i
end
set me 0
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
while (m!="")
rdata m t rid cx cy
if (t=="P")
getpos2 x y
distance dm rid
if (sig>0)
rgauss g
set gs g/isg
set dm dm+gs
end
cdistance dc x y cx cy
set e dm-dc
if (e<0)
set e 0-e
end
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
read m
end
delay 100
