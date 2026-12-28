import subprocess,os,glob
def send(OUT,B):
    """Every picture goes to the branch as soon as it is there."""
    os.makedirs('s',exist_ok=True)
    for f in glob.glob(OUT+'/*.png'): subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f,'-q:v','3','s/'+os.path.basename(f)[:-4]+'.jpg'],check=True)
    subprocess.run(f'''cd s && rm -rf .git && git init -q -b x && git add . && git -c user.name=github-actions -c user.email=github-actions@github.com commit -qm "free trial" && git push -qf "https://x-access-token:$GH_TOKEN@github.com/$GITHUB_REPOSITORY" "x:refs/heads/pictures/trial-{B}"''',shell=True)
