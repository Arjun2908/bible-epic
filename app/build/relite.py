import cv2,glob,os,multiprocessing as mp
def j(f):
    o='blkl/'+os.path.basename(f)
    if not os.path.exists(o): cv2.imwrite(o,cv2.imread(f),[cv2.IMWRITE_WEBP_QUALITY,40])
with mp.Pool(2) as p: p.map(j,glob.glob('blk/*.f.webp'))
print(sum(os.path.getsize(x) for x in glob.glob('blkl/*'))/1e6)
