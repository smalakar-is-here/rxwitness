atget id id
getpos2 x y
loop
read m
if (m!="")
rdata m t rid cx cy
distance dm rid
drssi dr
set la y*3.14159265/180
math cos cl la
set dx (cx-x)*111320*cl
set dy (cy-y)*110574
set dc dx*dx+dy*dy
math sqrt dc dc
cprint "S" id " from S" rid " dist=" dm " drssi=" dr " dc=" dc " t=" t
led 1 4
printfile id rid dm dc
end
data p "P" id x y
send p *
delay 1000
