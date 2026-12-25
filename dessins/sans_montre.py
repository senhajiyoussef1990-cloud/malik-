"""Enlève la montre dessinée par erreur au poignet du renard (sa fiche n'en a pas) : manchette et main redessinées"""
import cv2, numpy as np, os, sys
K = 8
from sans_montre_outils import courbe
def retouche(nom, boite, formes):
    s = f"brut/{nom}.png"; o = f"brut/{nom}_montre.png"
    if not os.path.exists(o): os.replace(s, o)
    i = cv2.imread(o); x, y, w, h = boite; z = cv2.resize(i[y:y + h, x:x + w], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); p = lambda C: np.int32((np.float32(C) - (x, y) + .5) * K)
    for f in formes:
        if f[0] == "plein": cv2.fillPoly(z, [p(np.vstack([courbe(c) if len(c) > 2 else np.float32(c) for c in f[1]]))], [int(v) for v in np.median(i[f[2][1] - 1:f[2][1] + 2, f[2][0] - 1:f[2][0] + 2].reshape(-1, 3), 0)], cv2.LINE_AA)
        else: cv2.polylines(z, [p(courbe(f[1]) if len(f[1]) > 2 else f[1])], False, (8, 7, 10), int(f[2] * K), cv2.LINE_AA)
    i[y:y + h, x:x + w] = cv2.resize(cv2.GaussianBlur(z, (0, 0), 3), (w, h), interpolation=cv2.INTER_AREA); cv2.imwrite(s, i)
ext = [(575, 1072), (583, 1070), (593, 1073), (604, 1079), (615, 1088), (625, 1100), (633, 1111), (640, 1122)]; inn = [(568, 1082), (580, 1081), (593, 1086), (605, 1095), (614, 1107), (620, 1121), (621, 1139)]
retouche("g39_quiz", (540, 1050, 120, 120), [("plein", [[(566, 1087)], inn, [(616, 1142), (606, 1134), (600, 1124), (586, 1118), (574, 1108)]], (565, 1112)),
    ("plein", [inn[2:], [(615, 1142)], [(613, 1141), (615, 1128), (609, 1113), (599, 1100), (590, 1091)]], (609, 1123)), ("plein", [ext, [(634, 1129)], inn[::-1]], (631, 1106)), ("trait", inn, 2.6), ("trait", [(640, 1123), (634, 1130), (621, 1140), (615, 1144)], 3.4), ("trait", [(575, 1071), (569, 1080), (562, 1087)], 3)])
e2 = [(634, 706), (645, 709.5), (657, 719), (669, 731)]; i2 = [(629, 712.5), (637, 714), (646, 719.5), (654, 726), (660, 733), (663.5, 740)]
retouche("g39_duo2", (600, 680, 90, 90), [("plein", [[(627, 717)], i2, [(655.5, 746), (652, 752), (638, 744), (632, 728)]], (630, 732)), ("plein", [i2[2:], [(655.5, 747), (652, 755)], [(650, 748), (652, 739), (647, 727)]], (650, 750)), ("plein", [e2, [(665, 738)], i2[::-1]], (650, 716)), ("trait", i2, 2), ("trait", [(664, 740), (656, 746), (654.5, 752)], 2.4)])
cu = [(547, 768.5), (540, 775.5), (533.5, 783), (531, 791), (531.5, 800)]
retouche("g39_duo3", (470, 730, 110, 90), [("plein", [[(506, 763), (518, 764), (530, 764), (540, 766)], cu, [(524, 794), (513, 785), (508, 776)]], (505, 773)), ("plein", [cu[1:], [(524, 794)], [(526, 788), (529, 781), (536, 774)]], (528, 792)), ("trait", [(503, 761.5), (517, 762.5), (530, 762.5), (540, 764.5), (550, 767.5)], 2), ("trait", cu, 1.4), ("trait", [(511, 785), (521, 793), (533, 802.5)], 2)])
a = cv2.imread("brut/g39_quiz.png")[950:1250, 400:700]; b = cv2.imread("brut/g39_duo3.png")[680:880, 430:630]
cv2.imwrite(sys.argv[1], np.hstack([cv2.resize(a, (800, 800), interpolation=cv2.INTER_CUBIC), cv2.resize(b, (800, 800), interpolation=cv2.INTER_CUBIC)]))
