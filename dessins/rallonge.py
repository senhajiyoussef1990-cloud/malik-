"""Allonge un plan net : après la dernière image, retour en douceur jusqu'à l'image a puis de nouveau jusqu'à la fin (la bouche suit). À lancer après retouche.py.
usage : python3 rallonge.py <nom> <a>"""
import sys, json, os, subprocess
n, a = sys.argv[1], int(sys.argv[2]); f = f"film/ici/net/{n}.mp4"; N = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split(",")[0])
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-filter_complex", f"split=3[a][b][c];[b]trim=start_frame={a}:end_frame={N - 1},reverse,setpts=PTS-STARTPTS[r];[c]trim=start_frame={a + 1}:end_frame={N},setpts=PTS-STARTPTS[s];[a][r][s]concat=n=3", "-r", "24", "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", f + ".long.mp4"], check=True); os.replace(f + ".long.mp4", f)
J = f.replace(".mp4", ".bouche.json")
if os.path.exists(J): b = json.load(open(J)); json.dump(b + b[a:N - 1][::-1] + b[a + 1:N], open(J, "w"))
print(n, N, "->", N + 2 * (N - 1 - a))
