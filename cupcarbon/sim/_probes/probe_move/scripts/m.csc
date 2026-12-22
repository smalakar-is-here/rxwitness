atget id id
getpos2 x y
cprint "A " x " " y
move 23.78 90.405 0 50
getpos2 x y
cprint "B " x " " y
loop
getpos2 x y
time t
cprint "L " t " " x " " y
delay 1000
