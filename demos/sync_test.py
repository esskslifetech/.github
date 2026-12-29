"""Python 3 + FFmpeg. Run in an empty directory. No external media required."""
from pathlib import Path
from subprocess import check_output
from array import array
import sys
try:
    from imageio_ffmpeg import get_ffmpeg_exe
    FFMPEG = get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"

def ff(*args):
    return check_output([FFMPEG, "-nostdin", "-v", "error", *map(str,args)])

def measure(path):
    # The flash and tone are content markers. Both streams start at zero.
    pixels = ff("-i", path, "-vf", "scale=1:1,format=gray", "-f", "rawvideo", "-")
    samples = array("h", ff("-i", path, "-ac",1,"-ar",48000,"-f","s16le","-"))
    if sys.byteorder != "little":
        samples.byteswap()
    flash = next((i for i,y in enumerate(pixels) if y > 180), None)
    beep = next((i for i,y in enumerate(samples) if abs(y)>1500), None)
    if flash is None or beep is None:
        raise ValueError("Missing sync marker")
    return 1000*(beep/48000-flash/25)

def test():
    late, fixed = Path("late.mp4"), Path("fixed.mp4")
    if late.exists() or fixed.exists():
        raise FileExistsError("Run in a fresh folder to preserve existing files")
    ff("-n","-f","lavfi","-i",
       "color=black:s=640x360:r=25:d=2,drawbox=color=white:t=fill:enable='between(n,25,27)'",
       "-f","lavfi","-i","aevalsrc='0.2*sin(2*PI*880*t)*between(t,1.24,1.36)':s=48000:d=2",
       "-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac",late)
    # Correct the known constant offset, preserving the video bitstream.
    ff("-n","-i",late,"-af","atrim=start=0.24,asetpts=PTS-STARTPTS,apad,atrim=end=2",
       "-c:v","copy","-c:a","aac","-t",2,fixed)
    for path,expected in [(late,240),(fixed,0)]:
        offset = measure(path)
        aligned = abs(offset) <= 40
        print(f"{path}: audio minus video {offset:+.2f} ms | aligned within one frame: {aligned}")
        if abs(offset-expected)>5 or aligned != (expected==0):
            raise RuntimeError("Unexpected marker timing")

if __name__ == "__main__":
    test()
