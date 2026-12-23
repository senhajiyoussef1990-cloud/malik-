import subprocess,json
V='/home/user/malik-/super_betes/ep08_les_super_sens/voix/';M='/home/user/malik-/super_betes/musique_libre/Thatched Villagers.mp3';F='/home/user/malik-/super_betes/anim/fonts/Montserrat.ttf'
dur=lambda f:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
vs=['s4_00','s4_01','s4_02'];t=.6;pos=[]
for v in vs: pos.append(t);t+=dur(V+v+'.mp3')+.5
T=round(t+.6,2)
C=[('13683090',2,1.0),('12419426',0,1.0),('13683090',30,1.0),('12596712',1,1.0),('12419429',2,1.0),('7499056',1,1.0),('12596723',3,1.0),('13683090',62,1.25),('12419422',1,1.2),('12596712',9,1.0),('13683090',95,1.0),('12419427',1,1.0)]
L=T/len(C);print('durée',T,'plan',round(L,2),'voix',pos)
P=[]
for k,(c,s,z) in enumerate(C):
    n=min(s,max(0,dur(f'clips/{c}.mp4')-L-.1))
    P.append(subprocess.Popen(['ffmpeg','-v','error','-y','-ss',str(n),'-i',f'clips/{c}.mp4','-t',f'{L:.3f}','-an','-vf',f"fps=24,scale={int(1920*z/2)*2}:-2,crop=1920:1080,eq=contrast=1.04:saturation=1.06",'-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-threads','2',f'dm{k:02d}.mp4']))
    if len(P)==3: [p.wait() for p in P];P=[]
[p.wait() for p in P]
open('dm.txt','w').write(''.join(f"file 'dm{k:02d}.mp4'\n" for k in range(len(C))))
a=f"if(lt(t,8.5),0,if(lt(t,9),(t-8.5)*2,if(lt(t,12.5),1,if(lt(t,13),(13-t)*2,0))))"
tx=[f"drawbox=x=120:y=850:w=5:h=100:color=0xE0B050@0.9:t=fill:enable='between(t,8.7,12.8)'",f"drawtext=fontfile={F}:text='ÉLÉONORE':fontsize=64:fontcolor=white:x=150:y=852:shadowx=2:shadowy=2:alpha='{a}'",f"drawtext=fontfile={F}:text='Éléphante d’Afrique · savanes d’Afrique':fontsize=32:fontcolor=white:x=150:y=920:shadowx=2:shadowy=2:alpha='{a}'",f"drawtext=fontfile={F}:text='SUPER-BÊTES':fontsize=26:fontcolor=white@0.7:x=1640:y=58",f"fade=t=in:d=0.5,fade=t=out:st={T-1}:d=1"]
cmd=['ffmpeg','-v','error','-y','-f','concat','-i','dm.txt']
for v in vs: cmd+=['-i',V+v+'.mp3']
cmd+=['-i',M,'-filter_complex',f"[0:v]{','.join(tx)}[v];"+''.join(f"[{i+1}:a]aresample=48000,adelay={int(p*1000)}:all=1[a{i}];" for i,p in enumerate(pos))+f"[{len(vs)+1}:a]aresample=48000,volume=-19dB,afade=t=out:st={T-2}:d=2[m];"+''.join(f'[a{i}]' for i in range(len(vs)))+f"[m]amix=inputs={len(vs)+1}:normalize=0:duration=longest,atrim=0:{T},loudnorm=I=-16:TP=-1.5,aresample=48000[a]",'-map','[v]','-map','[a]','-t',str(T),'-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','Essai_vraies_videos_Eleonore.mp4']
subprocess.run(cmd,check=True)
