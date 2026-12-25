P=../../v/bin/python
$P montage_nature.py plan_ouverture1_n ../rv_n o_x.mp4 0,1 & $P montage_nature.py plan_fin1_n ../rv_n f_x.mp4 6 & wait
$P - <<'Y'
import sys,subprocess; sys.path.insert(0,'.')
def n(f): return int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
for m,x,f,i,j in (('plan_ouverture1_n','o_x.mp4','Ep01_ouverture_3D',0,1),('plan_fin1_n','f_x.mp4','Ep01_fin_3D',6,6)):
    S=__import__(m).S; a,b=round(S[i][0]*24),round(S[j][1]*24); F=f'../films/{f}.mp4'; T=n(F); assert n(x)==b-a,(n(x),a,b)
    fc=(f'[0:v]split[p][q];[p]trim=end_frame={a},setpts=PTS-STARTPTS[p1];' if a else '[0:v]null[q];')+f'[q]trim=start_frame={b},setpts=PTS-STARTPTS[q1];'+('[p1]' if a else '')+f'[1:v][q1]concat=n={3 if a else 2}:v=1:a=0[v]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',F,'-i',x,'-filter_complex',fc,'-map','[v]','-map','0:a','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-r','24','-c:a','copy','-movflags','+faststart',f'../films/{f}_v2.mp4'],check=True); print(f,T,n(f'../films/{f}_v2.mp4'),a,b)
Y
