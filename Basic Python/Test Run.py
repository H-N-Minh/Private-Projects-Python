inp_text = "24 535 664 789 1017 744 1919 360 369 343 579 1103 483 1711 839 1059 167 361 322 557 1294 1080 975 1091 723 510 1182 793 1576 824 1567 415 511 826 1330 724 2391 480 824 615 1648 1179 945 587 866 978 1508 901 3432 1829 999 1244 926 2316 1023 510 219 411 441 169 219 1184 540 286 1496 769 911 891 559 1325 694 808 398".split()

inp_list = []
for x in inp_text:
    inp_list.append(int(x))


def triangle(a,b,c):
    if a>b: t=a; a=b; b=t
    if b>c: t=b; b=c; c=t
    if a + b >= c:
        return 1
    else:
        return 0


answer = ""

for x in range(1, inp_list[0]*3 + 1, 3):
    answer += str(triangle(inp_list[x], inp_list[x+1], inp_list[x+2])) + " "
print(answer)


