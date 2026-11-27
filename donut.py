from math import sin, cos, pi
from time import sleep, perf_counter

x,y,z = [],[],[]
nx,ny,nz=[],[],[]
r = 1
WIDTH, HEIGHT = 50,25
camZ = 4
fx = []
fy = []
l = 1
frame = [" "]*1250
ooz = [0.0]*1250
brightness = ".,-~:;=!*#$@@"
li, lj = -35, 135

#creating points
for i in range(0, 360, 5):
    for j in range(0,360, 5):
        x.append((2-r*cos(j*pi/180))*cos(i*pi/180))
        y.append((2-r*cos(j*pi/180))*sin(i*pi/180))
        z.append(r*sin(j*pi/180))

        nx.append(x[-1] - 2*cos(i*pi/180))
        ny.append(y[-1] - 2*sin(i*pi/180))
        nz.append(z[-1])



#printing the frame out on the screen
while True:
    start = perf_counter()
    #deleting previous frame

    print("\x1b[3J", "\x1b[H", end = "")
    #creating the frame
    lx,ly,lz = (cos(li*pi/180)*cos(lj*pi/180)), sin(li*pi/180), cos(li*pi/180)*sin(lj*pi/180)
    for px, py, pz, pnx,pny,pnz  in zip(x, y, z, nx,ny,nz):
        tempx = (l*px)/(camZ - pz)
        tempy = (l*py)/(camZ - pz)

        if tempx < 1 and tempx > -1 and tempy < 1 and tempy > -1:
            fx.append((tempx + 1) * (WIDTH-1)/2)
            fy.append((tempy + 1) * (HEIGHT-1)/2)
            index = WIDTH*round(fy[-1]) + round(fx[-1])
            if ooz[index] < 1/(camZ - pz):
                isback = (pnx)*(-px) + (pny)*(-py) + (pnz)*(camZ-pz)
                if isback < 0:
                    continue
                else:
                    value = (pnx)*lx + (pny)*ly + (pnz)*lz
                    frame[index] = brightness[max(0, int(value*12))]
                    ooz[index] = 1/(camZ - pz)
            else:
                continue
        else:
            continue

    elapsed = perf_counter() - start

    for i in range(HEIGHT):
        print("".join(frame[i*WIDTH:(i+1)*WIDTH]))

    fx = []
    fy = []
    frame = [" "]*1250
    ooz = [0.0]*1250
    # if (camZ > 2):
    #     camZ -= 0.01
    # else:
    #     camZ = 2
    lj = (lj + 1) % 360

    sleep(max(0, 0.03 - elapsed))


# print("\x1b[H") --important thing, moving cursor to the row 1 column 1 and rewriting stuff. use [2J for just erasing everything 