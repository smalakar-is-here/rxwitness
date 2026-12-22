set a 5
set b 3
cprint "--sub"
set e a-b
cprint "--add"
set e a+b
cprint "--mul"
set e a*b
cprint "--div"
set e a/b
cprint "--abs"
math abs e e
cprint "--sqrt"
math sqrt e e
cprint "--rgauss"
rgauss g
cprint "--cdist"
cdistance d 90.4 23.78 90.401 23.78
cprint "--cmp"
if (a>b)
cprint "--in"
end
cprint "--done " d " " g
loop
delay 1000
