atget id id
getpos2 x y
set tl x+0.03
move tl y 0 10
loop
getpos2 x y
time t
distance dm 2
cdistance dc x y 90.4 23.78
cprint "M " t " " x " " dm " " dc
delay 1000
