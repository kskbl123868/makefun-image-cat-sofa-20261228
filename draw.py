"""The Perfect Fit. Original artwork drawn in a 1024-unit square with Pillow."""

from contextlib import contextmanager
from math import ceil, cos, dist, pi, radians, sin
from pathlib import Path
import re

from PIL import Image, ImageDraw

S = 3
SIZE = 1024
ink = "#301d34"
night = "#1b1930"
milk = "#fff9e7"
white = "#fffef5"
toast = "#f8d7a3"
wine = "#8a2842"
ruby = "#ce3746"
red = "#ee4b4e"
pink = "#ff7161"
peach = "#ffad85"
fur = "#292940"
blue = "#424363"

canvas = Image.new("RGB", (SIZE*S, SIZE*S), "#8ad6ce")
pen = ImageDraw.Draw(canvas)
matrix = (1, 0, 0, 1, 0, 0)


def xy(x, y):
    a, b, c, d, h, k = matrix
    return a*x + c*y + h, b*x + d*y + k


@contextmanager
def place(x, y, angle=0, scale=1, flip=False):
    """Group a set of marks in a local coordinate system."""
    global matrix
    old = matrix
    a, b, c, d, _, _ = old
    u, v = cos(radians(angle))*scale, sin(radians(angle))*scale
    f = -1 if flip else 1
    matrix = (f*(a*u+c*v), f*(b*u+d*v), c*u-a*v, d*u-b*v, *xy(x, y))
    try:
        yield
    finally:
        matrix = old


def curve(data):
    """Sample a single contour of lines and quadratic or cubic Beziers."""
    tokens = iter(re.findall(r"[MLQCZ]|-?\d+(?:\.\d+)?", data))
    pts = []
    for letter in tokens:
        if letter == "Z":
            pts.append(pts[0])
            continue
        p = [(float(next(tokens)), float(next(tokens)))
             for _ in range(dict(M=1, L=1, Q=2, C=3)[letter])]
        if len(p) == 1:
            pts.extend(p)
            continue
        p.insert(0, pts[-1])
        length = sum(dist(v, w) for v, w in zip(p, p[1:]))
        n = min(90, max(6, ceil(length / 5)))
        for i in range(1, n+1):
            t = i/n
            s = 1-t
            weights = ((s*s, 2*s*t, t*t) if letter == "Q" else
                       (s**3, 3*t*s*s, 3*s*t*t, t**3))
            pts.append(tuple(sum(x*w for x, w in zip(axis, weights))
                             for axis in zip(*p)))
    return pts


def points(data):
    pts = curve(data) if isinstance(data, str) else data
    return [(round(a*S), round(b*S)) for a, b in (xy(*p) for p in pts)]


def shape(data, fill, edge=None, width=5):
    pts = points(data)
    if fill:
        pen.polygon(pts, fill)
    if edge:
        w = max(1, round(S*width*dist(matrix[:2], (0, 0))))
        pen.line(pts, fill=edge, width=w, joint="curve")
        r = (w-1)/2
        for x, y in (pts[0], pts[-1]):
            pen.ellipse((x-r, y-r, x+r, y+r), fill=edge)
    return data


def line(data, color=ink, width=4):
    shape(data, None, color, width)


def oval(x, y, rx, ry, fill, edge=None, width=5, angle=0):
    with place(x, y, angle):
        n = min(256, max(24, int(max(rx, ry)*2)))
        return shape([(rx*cos(i*2*pi/n), ry*sin(i*2*pi/n))
                      for i in range(n+1)], fill, edge, width)


@contextmanager
def inside(data):
    """Keep the following paint within the given outline."""
    pts = points(data)
    xs, ys = zip(*pts)
    box = min(xs), min(ys), max(xs)+1, max(ys)+1
    mask = Image.new("L", (box[2]-box[0], box[3]-box[1]))
    ImageDraw.Draw(mask).polygon([(x-box[0], y-box[1]) for x, y in pts], 255)
    before = canvas.copy()
    yield
    paint = canvas.crop(box)
    canvas.paste(before)
    canvas.paste(paint, box, mask)


def lamp():
    # An askew pleated shade and a bead chain.
    plum = "#683047"
    oval(955,683,75,9,"#c57448")
    oval(964,673,60,10,"#c87a44",plum,4)
    oval(964,668,53,9,"#ffd476",plum,4)
    shape("M930 666 Q955 664 957 642 L973 642 Q974 665 1001 666 Z","#ed9b43",plum,4)
    line("M965 100 L965 645",plum,18)
    line("M963 100 L963 645","#eb9f4b",8)
    line("M962 100 L962 645","#ffdb74",3)
    with place(976,102,9,.91):
        oval(0,-75,10,17,"#e59442",plum,5)
        shape("""M-73 -58 Q0 -80 73 -58 L116 61 Q0 82 -116 61 Z""",
              "#ffc958",plum,6)
        shape("M-70 -56 Q-45 -64 -24 -64 L-29 59 L-111 58 Z","#ffe892")
        for i in [-61,-37,-9,23,51]:
            shape([(i,-59),(i*1.42,50),(i*1.22+10,50)],"#ffdc71")
        line("M-72 -52 Q-20 -72 72 -54","#ee9845",4)
        oval(0,60,116,18,"#e77e41",plum,5)
        oval(0,63,100,12,"#fff7bf")
        oval(0,73,20,18,"#fff8d7",plum,4)
        shape("M-106 36 Q-125 58 -116 63 Q0 40 116 63 L106 36 Q0 18 -106 36 Z","#f9a842",plum,4)
        line("M-99 43 Q0 24 99 43","#ffe270",5)
        line("M-83 47 L-64 44",milk,3)
    line("M1002 179 L1002 255",plum,2)
    for y in range(183,251,9):
        oval(1002,y,3.6,3.6,"#eda749",plum,1.6)
    oval(1002,255,7,10,"#ffc34b",plum,3)


def rug():
    oval(488,975,774,253,"#247782","#205067",6)
    oval(488,970,751,236,"#31989b","#f3c273",5)
    oval(488,973,708,225,None,"#64c5af",4)
    for j in range(81):
        t = j*pi/80
        with place(488+729*cos(t),973-231*sin(t),-90-t*180/pi):
            oval(0,0,5.5,3.7,"#a5dabb")
    # The outer stripe returns just inside the bottom of the frame.
    line("M-30 958 Q177 1040 525 1026 Q858 1023 1068 935","#257e87",28)
    line("M-30 966 Q177 1048 525 1034 Q858 1031 1068 943","#72ccae",6)
    oval(321,756,473,36,"#69384a")
    oval(327,769,400,32,"#205062")


def room():
    shape("M0 0 L1024 0 L1024 635 L0 635 Z", "#87d3cc")
    shape("M0 0 L770 0 L40 630 L0 630 Z", "#b0e8d4")
    for j in range(6):
        for i in range(11):
            with place(107*i+54*(j%2),36+105*j):
                c = "#99ddcb" if 107*i+105*j < 688 else "#74c6c6"
                shape("M-19 0 Q-4 -3 0 -27 Q4 -3 19 0 Q4 3 0 27 Q-4 3 -19 0 Z",c)
                oval(52,0,3,3,c)
    shape("M0 625 L1024 625 L1024 1024 L0 1024 Z", "#f9be76")
    line("M0 599 L1024 599","#3b7580",65)
    line("M0 602 L1024 602","#ffe1a4",45)
    line("M0 592 L1024 592","#f7b368",6)
    line("M0 631 L1024 631","#b56b52",9)
    for y in [689, 768, 883, 1012]:
        line([(0,y),(1024,y)], "#cf885b", 4)
        line([(0,y+5),(1024,y+5)], "#ffda8f", 4)
    line("M965 690 L1004 772","#cf885b",4)
    line("M914 669 Q956 659 1010 666","#f0a963",3)
    line("M960 806 L995 806","#ffde9d",5)
    line("M865 625 L989 883","#d28b55",4)
    lamp()
    rug()



def dent():
    # The ears, little paws and hooked tail echo the sitter's silhouette.
    cut = """M185 410 Q141 421 107 400 C53 364 93 293 118 318
             C135 333 109 340 116 358 Q123 378 184 363
             Q189 344 205 331 Q161 319 146 279 L151 279
             Q138 250 142 225 Q135 171 141 154 Q146 139 169 152
             Q198 167 224 192 Q270 181 314 192 Q344 160 375 148
             Q400 139 401 157 Q406 206 396 235 Q408 264 399 278
             L404 277 Q391 314 349 330 Q379 364 375 402
             Q373 431 343 427 Q327 446 281 434 Q249 445 227 433
             Q191 436 185 410 Z"""
    with place(0,6):
        shape(cut,peach,peach,9)
    shape(cut,"#94273f",wine,6)
    with inside(cut):
        shape("""M111 366 Q97 349 108 335 Q78 366 128 390 L181 379 L174 357 L229 328
                 L164 283 L153 165 L221 208 Q282 197 317 209 L392 162 L388 242
                 Q391 287 335 322 L414 374 L384 465 L106 473 L71 373 L73 329 Z""",ruby)
        shape("M110 380 Q154 417 213 381 L228 423 Q305 418 380 376 L411 447 L98 461 Z","#df3c42")
        shape("M157 180 L162 230 L199 204 Z", "#bc2b40")
        shape("M382 179 L341 204 L374 234 Z", "#bc2b40")
        for x in [252,309]:
            oval(x,413,22,17,"#b32c40")
            line([(x-9,425),(x-8,417)],wine,3)
            line([(x+7,426),(x+8,417)],wine,3)
    for fold in [
        "M143 215 Q127 192 94 192 Q123 196 144 224 Z",
        "M158 300 Q128 304 117 285 Q136 300 153 293 Z",
        "M192 174 Q177 146 182 138 Q186 155 208 181 Z",
        "M243 192 Q256 171 248 155 Q264 172 255 190 Z",
        "M327 183 Q338 139 350 135 Q337 152 340 174 Z",
        "M400 200 Q421 168 448 182 Q426 180 400 214 Z",
        "M398 257 Q421 264 437 236 Q431 262 400 268 Z",
        "M361 346 Q397 338 417 353 Q394 347 367 358 Z",
        "M373 392 Q397 409 411 398 Q404 413 371 402 Z",
        "M192 417 Q178 436 154 438 Q184 438 207 426 Z",
        "M96 388 L76 396 Q97 393 106 399 Z",
    ]:
        shape(fold,"#d63c47")


def backrest():
    shape("""M22 531 L15 233 Q8 118 103 99 Q361 56 749 94
             Q848 105 868 227 L854 539 L27 618 Z""",ruby,ink,9)
    shape("M40 211 Q16 131 97 108 Q304 65 704 97 Q391 88 206 133 Z",pink)
    line("M111 105 Q247 83 393 87",peach,5)
    line("M407 87 L455 88",peach,5)
    right = shape("""M489 468 Q502 347 493 192 Q489 112 566 109
                   Q672 100 759 119 Q830 137 842 246 L824 492 Z""",red,ink,7)
    with inside(right):
        shape("M467 104 L797 87 Q843 117 829 257 Q806 127 706 130 Q514 107 513 191 L505 351 L479 415 Z",pink)
        shape("M771 123 Q841 214 752 409 Q628 463 497 423 L485 482 L853 498 L855 137 Z",ruby)
        line("M514 259 Q513 194 524 159 Q534 122 648 128 Q748 128 775 142",peach,4)
        line("M514 273 L514 297",peach,4)
    left = shape("""M45 505 Q32 388 41 216 Q43 125 129 115 Q303 89 446 113
                    Q494 121 502 185 Q517 319 497 437 Q493 464 472 480 Z""",
                 pink,ink,8)
    with inside(left):
        shape("M15 495 L16 215 Q37 112 101 111 L433 85 Q494 105 499 170 Q383 98 125 136 Q72 144 66 235 L60 403 Z","#ff8e6d")
        shape("""M34 386 L84 358 Q157 449 229 444 Q412 457 457 414
                 Q495 316 484 143 L523 168 L517 490 L40 492 Z""",red)
        shape("M33 390 Q109 430 200 449 Q286 459 443 440 Q488 433 502 309 L519 479 L28 476 Z",ruby)
        line("M58 360 Q44 166 100 145 Q182 111 400 124 Q458 125 473 149",peach,5)
        line("M66 179 Q88 122 210 123",milk,3)
        line("M473 167 Q502 234 475 407 Q470 434 439 441",ruby,4)
        line("M73 341 L73 259 Q74 211 86 184",peach,2)
    dent()


def bench():
    for x in [72,411,783]:
        with place(x,692):
            shape("M-34 0 L35 0 L19 73 Q0 83 -19 73 Z","#713546",ink,8)
            shape("M-21 33 L9 33 L6 70 L-12 72 Z","#aa5040")
            line("M-19 61 L-20 44",peach,4)
            line("M-17 68 Q0 71 21 66","#f6b047",5)
    shape("M38 515 L797 522 L788 670 Q771 710 720 712 L81 711 Q32 711 33 681 Z",
          ruby, ink,8)
    shape("M56 560 L704 560 L708 661 Q579 635 456 637 Q261 623 149 669 L33 663 Z",wine)
    line("M90 690 Q338 682 607 689",wine,6)
    line("M127 692 Q355 685 583 691",pink,3)
    # Two separate box cushions with a raised cord at the front edge.
    shape("M451 476 Q475 445 532 447 L769 451 L779 607 L413 613 Q470 595 451 476 Z",
          red,ink,8)
    shape("M435 484 Q477 447 548 452 L704 455 L718 516 Q601 533 437 519 Z",pink)
    shape("M462 506 Q507 489 611 502 L637 571 L620 617 L419 611 Z",ruby)
    line("M454 525 Q505 519 576 526",wine,6)
    line("M454 527 L538 526",pink,4)
    cushion = shape("""M74 516 Q108 452 162 450 Q310 439 420 450
                    Q453 452 464 502 Q479 572 450 602
                    Q436 621 392 622 Q233 631 127 613 Q61 594 74 516 Z""",red,ink,8)
    with inside(cushion):
        shape("M93 528 L97 414 L441 426 Q454 459 456 489 Q379 530 93 528 Z",pink)
        shape("""M137 483 Q257 454 366 467 Q392 477 360 481 Q257 497 137 483 Z""","#d83a44")
        shape("M142 489 Q278 507 440 489 Q385 520 158 514 Z","#ff9170")
        shape("""M99 456 Q197 454 162 564 Q148 605 320 600
                 Q461 606 465 552 L458 636 L97 638 Z""",ruby)
        line("M109 514 Q210 531 410 515 Q452 513 461 493",wine,6)
        line("M132 511 Q293 527 405 512 Q446 510 458 492",peach,5)
        line("M199 517 L290 518",milk,3)
        line("M153 583 Q184 618 365 607",pink,3)
        for i in range(14):
            x = 153 + i*20
            y = 533 - ((x-263)/56)**2
            line([(x,y),(x+9,y-0.5)],pink,2)


def arm():
    roll = shape("""M-67 510 C-130 423 38 320 112 397 Q148 419 145 459
                 Q146 493 120 519 L119 656 Q120 710 76 709 L-62 707 Z""",
                 red, ink, 8)
    with inside(roll):
        shape("M57 499 L132 426 Q143 528 100 530 L101 646 L-9 669 L-7 523 Z",ruby)
        shape("M-6 500 Q41 515 97 488 Q24 546 -10 531 Z",wine)
        shape("M-52 427 Q10 322 96 366 Q157 396 131 464 Q50 396 -52 427 Z",pink)
        line("M-11 404 Q60 348 109 394",peach,5)
        line("M110 506 L108 618",pink,4)
    line("M10 406 C65 368 134 404 124 463 Q114 523 45 523",wine,6)
    oval(48,456,67,62,pink,ink,7)
    oval(48,456,56,51,red,peach,4)
    shape("M-7 464 Q17 531 88 481 Q69 509 38 505 Q0 499 -7 464 Z",ruby)
    line("M-5 438 Q9 400 54 405",milk,4)
    oval(49,455,13,13,ruby,wine,4)
    oval(46,451,7,5,pink)
    for a in range(0,360,60):
        with place(49,455,a):
            shape("M10 -3 Q30 0 43 -7 Q32 3 11 3 Z",ruby)
    line("M14 523 L11 601",pink,6)


def couch():
    backrest()
    bench()
    arm()



def fluff(x,y,size=1,angle=0,flip=False):
    """A torn wad of batting, with a pointed end and a scalloped edge."""
    with place(x,y,angle,size,flip):
        wad = shape("""M-40 11 Q-57 -8 -35 -16 Q-38 -32 -18 -28
                     Q-8 -50 16 -31 Q31 -24 32 -35 Q39 -23 28 -16
                     Q52 -13 41 7 Q46 28 25 27 Q16 43 -4 33
                     Q-13 49 -26 34 Q-48 37 -40 11 Z""",milk,ink,4.8)
        shape("""M-41 -2 Q-31 11 -16 4 Q-22 22 3 21 Q21 22 21 8 Q34 15 41 1
                 Q37 23 22 24 Q14 38 -5 29 Q-15 45 -24 31
                 Q-45 32 -36 10 Z""","#d7c7d6")
        shape("M-33 -9 Q-20 -15 -12 -10 Q-13 -31 8 -30 Q-12 -41 -17 -25 Q-31 -32 -33 -9 Z",white)
        line("M-32 -4 Q-22 -8 -18 1","#f8dfb9",3)
        line("M2 14 Q11 12 12 5","#f8dfb9",3)
    return wad


def lint(x,y,size=1,angle=0,flip=False,dark=False):
    with place(x,y,angle,size,flip):
        shape("""M-26 5 Q-30 -7 -18 -8 Q-16 -19 0 -13 Q8 -8 24 -18
                 Q21 -7 14 -4 Q20 -4 22 0 Q9 16 -2 13 Q-19 22 -19 11 Q-25 13 -26 5 Z""",
              fur if dark else milk, night if dark else ink,3.6)
        shape("M-23 1 Q-12 11 -9 2 Q-6 10 13 2 Q-4 16 -7 10 Q-15 19 -17 8 Z",blue if dark else "#d7c7d6")


def back_tears():
    # Three rake marks, starting deep and tailing away to points.
    for x,y,a,k in [(265,210,3,.9),(337,207,1,1.1),(388,246,-4,.91)]:
        with place(x,y,a,k):
            shape("""M3 -8 Q-25 59 -38 85 L-49 91 L-48 101 Q-72 132 -105 177
                     Q-95 114 -81 77 L-69 66 L-68 55 Z""", "#681b35")
            shape("""M0 0 Q-32 82 -46 87 L-53 98 Q-72 130 -105 176
                     Q-80 81 -83 81 L-74 78 L-67 54 Q-35 18 0 0 Z""", night)
            shape("""M-9 17 L-37 74 L-45 81 Q-52 99 -97 156
                     L-78 110 L-78 103 L-66 73 L-55 66 Q-49 43 -9 17 Z""","#c69299")
            shape("""M-9 17 L-38 76 L-48 82 L-53 97 Q-71 120 -94 151
                     L-68 88 L-71 88 L-52 57 L-45 54 Z""", milk)
            shape("M0 0 Q-11 31 -19 51 L-22 47 L-39 78 Z",ink)
            shape("M-49 103 L-53 114 Q-74 147 -101 172 Z",pink)
            shape("M-70 56 L-91 71 L-77 70 L-85 94 Z",red,ink,3)
            for i in range(3):
                line([(-55+i*6, 37-i*5), (-61+i*5, 34-i*6)],peach,2)
    shape("M314 265 L336 244 L327 270 Q316 271 311 298 L294 292 Z",ink)
    shape("M319 263 L332 251 L325 264 Q313 274 310 292 L300 289 Z",pink)
    line("M355 319 Q375 307 377 319 Q384 329 367 333",wine,3)
    line("M242 376 Q262 359 253 383 Q243 420 210 383",wine,3)
    fluff(226,378,.58,-4)
    lint(261,400,.54,22)
    lint(170,349,.44,-6,True)
    lint(153,385,.54,28,True,True)
    shape("M206 230 Q175 221 180 209 Q182 221 206 230 Z",wine)


def seat_tears():
    # One large, sagging rip has burst across the piping.
    shape("""M192 509 L228 502 L212 487 L259 489 L275 477 L302 488
             L358 470 L349 483 L393 478 L380 490 L433 484
             L402 503 L417 510 L380 533 L375 577 L332 595 L240 577 L243 537 Z""",
          "#49162f",ink,6)
    shape("M225 508 L297 505 L343 484 L336 494 L380 486 L359 506 L418 491 L373 537 L349 573 L258 565 Z",night)
    shape("M191 509 L213 492 L179 496 L218 484 L228 498 L244 504 Z",pink,wine,4)
    shape("M217 517 L278 519 L247 533 Q255 550 234 561 L236 544 L212 544 L221 535 L183 526 Z",red,ink,4)
    line("M179 515 L207 514 L213 510",peach,5)
    line("M193 520 L216 517",wine,4)
    line("M412 511 Q439 493 441 518 Q442 540 416 527",ink,3)
    line("M240 560 Q199 584 214 545",wine,3)
    line("M231 569 Q231 581 213 589",wine,3)
    # Clumps hang at different depths.
    fluff(259,510,.64,12,True)
    fluff(354,527,.78,-27)
    fluff(305,537,1.06,-16,True)
    fluff(246,558,.76,14)
    lint(210,576,.58,32,True)
    shape("""M324 521 Q362 507 385 511 L409 501 Q426 561 392 591 L371 616
             L366 607 L333 633 Q331 604 307 604 L316 588 L282 600 Q335 553 324 521 Z""",wine,ink,6)
    shape("""M338 520 L387 519 L405 507 Q412 563 371 597 L368 585 L339 616
             L338 597 L319 600 L333 574 L296 592 Q332 566 338 520 Z""",red)
    shape("M342 529 Q335 578 307 587 L327 559 L327 564 L340 519 L395 515 Z",pink)
    shape("M353 587 Q382 575 398 533 Q382 558 353 587 Z",ruby)
    line("M325 523 Q376 525 404 510",wine,7)
    line("M326 523 Q376 523 404 506",peach,4)
    for j in range(3):
        line([(359+11*j,543-j*3),(363+11*j,542-j*3)],peach,2)
    line("M384 609 Q371 631 361 637",wine,3)
    line("M392 603 Q369 648 348 642",wine,2)
    # Tufts of the kitten's dark undercoat mark the seat.
    lint(199,469,.82,-19,True,True)
    lint(168,491,.50,5,False,True)
    line("M160 478 Q163 469 176 465",night,2.8)
    line("M172 452 Q177 460 187 458",ink,2.5)
    shape("M222 462 Q251 473 259 455 Q247 467 222 462 Z",ink)



def tassel():
    line("M-4 0 Q13 -3 25 7",ink,7)
    shape("""M19 7 Q33 -2 45 16 L42 14 L47 25 Q39 25 27 18 L31 24 Q20 21 19 7 Z""",
          "#ed8638",ink,4)
    line("M27 8 L36 15","#ffdd70",3)
    oval(17,5,6,8,"#f9ba51",ink,3)


def pawprint(x,y,a,s,c):
    with place(x,y,a,s):
        shape("""M-21 12 Q-17 4 -9 2 Q0 -8 9 1 Q27 11 21 20
                 Q17 27 6 23 Q0 21 -9 24 Q-26 29 -21 12 Z""",c)
        for x,y,a in [(-23,-6,-25),(-9,-19,-10),(9,-19,10),(23,-6,25)]:
            oval(x,y,6.8,9,c,angle=a)


def pillow():
    oval(151,875,160,30,"#206778")
    oval(143,874,128,17,"#1c505f")
    with place(166,752,-25,.925):
        with place(128,83,27):
            tassel()
        with place(-127,86,159,flip=False):
            tassel()
        with place(129,-83,-29):
            tassel()
        cover = shape("""M-141 -99 Q-120 -102 -100 -94 Q-20 -128 93 -93 Q163 -116 133 -65
                  Q161 1 126 70 Q149 110 96 99 Q9 133 -100 94
                  Q-159 114 -131 72 Q-163 11 -135 -63 Q-153 -95 -141 -99 Z""",
              "#f6ac38",ink,8)
        with inside(cover):
            shape("""M-161 -96 L-113 -105 Q-74 -126 114 -120 L143 -87
                     Q122 -70 122 -44 Q-22 -110 -107 -54 Q-132 -33 -121 61
                     L-137 87 L-166 30 Z""","#ffd35e")
            shape("""M-133 64 Q-114 82 -79 64 Q-3 90 68 61 Q123 35 117 -42
                     L140 -88 L166 -12 L157 142 L-135 135 Z""","#de6735")
            shape("M-147 93 Q-101 80 -92 53 L-112 72 Q-117 62 -146 54 Z","#dc6e38")
            shape("M100 51 Q112 75 140 74 L147 92 Q123 81 100 84 L119 76 Z",wine)
            shape("M137 -83 L113 -70 L88 -27 Q126 -59 134 -52 Z","#ed8739")
            shape("M-139 -94 L-120 -63 L-96 -43 L-108 -68 L-86 -62 Z","#ed8739")
            # Woven diamonds and a piped edge.
            for y in [-67, -22, 23, 68]:
                for x in range(-103,119,46):
                    x += 19*((y+67)//45 % 2)
                    with place(x,y,0,.69):
                        shape("M0 -22 L12 0 L0 22 L-12 0 Z","#ffe178")
                        oval(0,0,4,4,"#f8a044")
            seam = """M-136 -92 L-102 -84 Q-14 -115 95 -82 L126 -87 L114 -64
                     Q144 -5 112 66 L123 90 L92 82 Q0 112 -102 80
                     L-126 87 L-115 64 Q-142 -1 -120 -62 Z"""
            line(seam,"#a63f39",5)
            with place(0,-3):
                line(seam,"#ffe68a",4)
            line("M-91 -84 Q-52 -98 -25 -96",milk,5)
        pawprint(-37,8,32,1.18,"#cc6332")
        pawprint(44,-29,61,1,"#cc6332")
        lint(-66,51,.77,-10,True,True)
        line("M-56 61 Q-44 66 -36 59",ink,3)


def trail():
    # Four little tracks through the loose filling.
    for x,y,a,s in [(337,837,47,.93),(366,917,64,.97),
                    (451,886,62,1),(509,960,80,.95)]:
        pawprint(x,y+4,a,s,"#1a626c")
        pawprint(x,y,a,s,milk)
    for x,y,r in [(301,864,3),(312,867,5),(321,866,2.6),(372,854,2),
                  (373,863,3),(399,880,3),(391,924,3),(381,926,2),
                  (414,902,2.9),(464,919,4),(452,923,2.4),(485,935,2.5),
                  (545,947,3),(544,935,2)]:
        oval(x,y,r,r,milk)
    oval(371,798,56,11,"#206778")
    fluff(387,775,.72,-7)
    lint(341,786,.76,16)
    oval(281,913,62,9,"#206778")
    fluff(281,892,.63,6,True)
    lint(235,903,.67,22)
    lint(431,962,.64,-27,True)
    lint(599,931,.53,-27)


def airborne():
    # The explosion thins out toward the cat's face.
    fluff(464,399,.63,60,True)
    lint(414,359,.62,-26)
    lint(458,234,.69,-57)
    lint(414,59,.78,-28,True)
    lint(524,509,.53,7)
    lint(431,660,.82,-44)
    fluff(104,278,.44,-12)
    for x,y,r in [(432,372,5),(421,384,2.5),(454,435,4),(504,525,3.5),
                  (386,83,3),(443,257,3),(89,305,4),(259,425,5),(274,432,3),
                  (414,675,4),(449,637,3),(392,749,5),(372,753,3)]:
        oval(x,y,r,r,milk,ink,1.6 if r > 4 else 0)
    line("M439 416 Q420 409 409 390",wine,3)
    line("M474 371 Q462 348 432 328",ruby,3)
    line("M440 236 Q427 258 432 281",ruby,3)
    line("M427 230 Q422 239 422 247",ruby,2.5)
    line("M85 270 Q67 281 76 297",ruby,3)
    line("M443 621 Q454 634 448 649",wine,3)
    line("M387 63 Q377 67 372 78",peach,3)


def scratches():
    back_tears()
    seat_tears()
    pillow()
    trail()
    airborne()



def shine(x, y, size, color=white, angle=0):
    with place(x, y, angle, size/20):
        shape("""M0 -24 Q2 -2 18 0 Q2 2 0 24 Q-2 2 -18 0 Q-2 -2 0 -24 Z""", color)


def halo():
    with place(707, 229, -10):
        oval(0,0,114,28,None,ink,25)
        oval(0,0,114,28,None,"#ff9d23",17)
        oval(0,-3,114,28,None,"#ffdf44",13)
        line("M-111 -9 Q-77 -37 29 -31",white,5)
        line("M-57 19 Q33 34 99 10","#fff9ab",6)
        shine(-98,10,29)
        shine(89,-20,19)
    for x,y,a in [(570,237,-16), (587,201,10), (621,163,36),
                  (813,264,40), (861,243,4)]:
        with place(x,y,a):
            shape("M-14 -4 Q-19 1 -14 5 L13 0 Z","#fffbbb")


def tail():
    oval(751,905,238,49,"#176472")
    oval(747,910,197,29,"#133b56")
    shape("""M666 837 C516 916 436 815 490 750
             Q510 721 535 718 L529 734 Q557 732 562 762
             C566 813 489 786 528 825 Q560 853 650 802 Z""",night, night, 9)
    shape("""M628 829 C552 868 455 846 490 750 Q510 721 535 718 L529 734
             Q557 732 562 762 Q563 788 534 797 Q494 806 531 830 L589 839 Z""", fur)
    # Cream tail tip
    shape("""M478 783 Q480 741 534 718 L529 735 Q557 732 562 762 Q563 788 529 800
             L516 810 Q513 787 495 790 L501 786 Z""",milk, night, 6)
    shape("M482 778 Q495 737 541 742 Q527 745 525 753 Q493 749 482 778 Z",white)


def mitt(x, y, angle, scale=1):
    with place(x, y, angle, scale):
        shape("""M-47 6 Q-46 -36 -11 -40 Q34 -49 46 -6
                 C55 21 36 40 0 40 Q-49 40 -47 6 Z""", "#d5bed0",night,7)
        shape("""M-43 4 Q-36 -41 -5 -37 Q32 -40 42 -3
                 C43 25 24 26 14 23 Q-5 32 -18 23 Q-41 27 -43 4 Z""",milk)
        shape("M-27 -16 Q-12 -37 14 -29 Q-8 -28 -27 -16 Z",white)
        for x in [-13,14]:
            with place(x,23):
                shape("M-6 10 Q-4 -18 5 -20 Q1 -11 0 11 Z",night)


def body():
    tail()
    outline = shape("""M652 580 Q661 657 609 728 L623 727
              C555 765 530 879 639 887 Q760 906 883 888
              C960 880 970 774 896 721 L912 726 Q878 687 860 578 Z""",fur,night,10)
    with inside(outline):
        shape("M527 890 Q615 858 627 773 Q645 788 652 811 L860 779 Q886 788 889 803 Q954 760 891 677 L974 748 L961 931 L548 947 Z",night)
        shape("M552 825 Q596 744 635 738 Q573 792 586 818 L599 799 Q574 840 608 865 L562 855 Z",blue)
        shape("M608 659 Q764 757 931 622 L902 553 L609 561 Z",night)
        shape("M890 736 Q939 754 943 811 Q922 756 890 736 Z",blue)
    for x,a in [(624,-19),(891,19)]:
        mitt(x,868,a,0.95)
    shape("""M671 703 Q670 762 652 847 Q705 877 752 846 Q803 867 854 848
             Q836 767 840 704""",fur,night,7)
    shape("""M671 724 Q697 830 665 848 L657 837 Z""",blue)
    shape("M822 746 Q834 817 846 847 L811 837 Z",night)
    shape("""M650 651 Q672 720 657 743 L682 730 Q697 777 737 801 L731 780
             Q753 801 751 833 Q795 786 811 747 L818 765 Q843 723 852 650 Z""","#d5bed0")
    shape("""M663 654 Q668 693 668 718 L689 705 Q692 743 724 772 L722 747
             Q747 765 754 800 Q795 744 793 723 L806 740 Q821 720 828 652 Z""",milk)
    shape("M669 684 Q761 717 843 678 L855 637 L665 642 Z","#d5bed0")
    shape("M752 892 L747 820 Q749 792 755 791 L760 889 Z",night)
    for x,a in [(706,4),(802,-4)]:
        mitt(x,883,a,1.04)


def eye():
    # Local origin at the centre of one eye. Both pupils glance up.
    oval(0,0,76,81,night,night,6)
    oval(0,2,70,75,"#d57731")
    oval(0,10,69,68,"#ffc348")
    shape("M-66 21 Q-41 80 16 69 Q58 60 68 16 Q57 79 1 78 Q-52 78 -66 21 Z","#ffef95")
    oval(3,-8,61,69,"#0e0c20")
    shape("M-55 3 Q-62 -70 6 -72 Q57 -66 62 -9 Q4 -39 -55 3 Z","#242441")
    shape("M-40 32 Q4 60 46 30 Q34 52 4 55 Q-26 55 -40 32 Z","#413654")
    shape("M-53 11 Q-43 45 -17 48 Q-38 47 -53 11 Z","#423658")
    oval(-18,-35,23,23,white)
    oval(13,-49,6,6,white)
    shine(29,19,14,white,8)
    oval(-32,27,5,5,"#cabce5")


def kitten_head():
    # Tufts break the contour at the cheeks and the crown.
    head = shape("""M-186 -39 Q-205 -113 -197 -179 Q-194 -217 -171 -202
             Q-112 -171 -82 -132 Q-42 -145 -16 -143 L-33 -165 Q-3 -163 13 -143
             Q20 -164 40 -164 L31 -142 Q69 -138 87 -130 Q123 -181 173 -202
             Q195 -213 197 -174 Q201 -92 183 -42
             Q206 1 208 30 L220 20 Q222 45 208 62 L223 63
             Q217 81 195 91 L210 96 Q172 165 26 171
             Q-128 183 -201 109 L-192 104 Q-215 93 -220 65 L-206 68
             Q-221 45 -220 20 L-206 31 Q-208 -4 -186 -39 Z""",fur,night,10)
    with inside(head):
        shape("""M-224 85 Q-220 -23 -159 -84 L-197 -218 L-88 -134
                 Q-32 -161 23 -146 Q77 -148 124 -103 Q87 -114 62 -108 L72 -100
                 Q-18 -142 -106 -89 Q-172 -76 -189 21 L-190 9 Z""", blue)
        shape("""M-201 -198 Q-196 -120 -180 -77 Q-188 -152 -179 -188
                 Q-141 -179 -97 -138 L-166 -230 Z""","#747193")
        shape("""M135 -158 Q204 -222 217 -183 L209 86 L162 154 L125 100
                 Q210 3 163 -63 L167 -55 Q185 -100 181 -173 Z""",night)
        shape("M-236 66 Q-169 132 0 120 Q155 132 239 24 L200 170 L-150 196 Z",night)
        shape("M-77 -127 Q-1 -157 47 -132 Q-6 -140 -77 -127 Z","#686789")
    for flip in [False,True]:
        with place(0,0,flip=flip):
            shape("""M-172 -70 Q-190 -183 -171 -173 Q-133 -151 -106 -111
                     Q-146 -101 -172 -70 Z""", "#ff9186",night,6)
            shape("M-169 -81 Q-173 -132 -167 -164 L-121 -117 Q-147 -161 -169 -81 Z","#d45570")
            shape("""M-174 -56 Q-171 -79 -154 -97 L-152 -89 L-130 -115
                     L-130 -103 Q-116 -117 -91 -117 Q-140 -91 -174 -56 Z""",blue)
            # lifted brows
            shape("M-127 -78 Q-109 -103 -74 -111 Q-56 -109 -73 -99 Q-102 -94 -127 -78 Z","#b4a5be")
    shape("""M0 -10 C11 47 42 72 108 66 Q154 60 169 86 L164 83 Q192 105 156 128
             Q111 166 0 167 Q-119 166 -164 125 Q-187 102 -154 82 L-165 85
             Q-140 59 -99 66 Q-16 71 0 -10 Z""","#d5bed0")
    shape("""M0 -10 C11 47 42 72 108 66 Q154 60 169 86 L164 83 Q188 104 152 120
             Q97 156 0 155 Q-94 157 -160 116 Q-184 101 -154 82 L-165 85
             Q-140 59 -99 66 Q-16 71 0 -10 Z""",milk)
    for side in (-1,1):
        with place(side*87,1):
            eye()
        with place(0,0,flip=side>0):
            oval(-127,86,25,11,"#ffa89c")
            for x in [-140,-129,-118]:
                line([(x,89),(x+4,83)],"#dc686e",2.8)
            for x,y in [(-83,93),(-66,103),(-72,87)]:
                oval(x,y,2.6,2.6,"#a88893")
            shape("M-123 99 Q-176 77 -247 81 Q-187 69 -123 94 Z",night)
            shape("M-135 107 Q-191 103 -232 126 Q-198 99 -135 102 Z",night)
            shape("M-120 113 Q-153 117 -181 145 Q-164 120 -120 109 Z",night)
    shape("M-14 79 Q0 72 14 79 Q20 84 0 95 Q-20 84 -14 79 Z","#f78089",night,4.5)
    oval(-6,82,4,2,white)
    line("M-23 103 Q-10 113 0 95 Q10 113 23 103",night,5)
    shape("M-9 118 Q0 122 9 118 Q0 127 -9 118 Z","#e7b597")


def cat():
    body()
    with place(756,492,-9):
        kitten_head()
    halo()


def evidence():
    cord = """M336 627 C344 682 308 695 349 740 C423 829 515 771 476 740
              C421 702 389 802 488 830 C609 865 488 968 643 957 Q711 954 705 909"""
    line(cord,ink,9)
    line(cord,pink,4)
    shape("M671 898 Q701 878 738 902 L726 929 L713 919 L695 933 L701 918 L676 930 Z",red,night,5)
    line("M681 900 Q695 890 731 903",peach,3)
    fluff(667,851,.56,10,True)
    lint(702,855,.46,-7)
    # One last wisp has lodged in the dark fur under the ear.
    fluff(583,417,.64,-10,True)
    lint(610,391,.46,-2)


def render():

    room()
    couch()
    scratches()
    cat()
    evidence()
    return canvas.resize((SIZE, SIZE), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    render().save(Path(__file__).with_name("entry.png"), optimize=True)
