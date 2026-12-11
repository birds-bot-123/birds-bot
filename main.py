import datetime, os, json, subprocess, shutil

today = datetime.date.today()
today_str = str(today)
day_num = today.timetuple().tm_yday

try:
    with open("state.json") as f:
        state = json.load(f)
    if state.get("last_date") == today_str:
        print("Aaj ki video pehle se ban gayi, dobara nahi banata.")
        exit()
except:
    state = {}

# --- Title / Description ---
BIRDS = ["Village Birds", "Morning Birds", "Village Birds", "Morning Birds", "Village Birds", "Morning Birds", "Village Birds", "Morning Birds", "Village Birds", "Morning Birds"]
MOODS = ["Relaxing", "Calming", "Peaceful", "Soothing", "Healing", "Meditation", "Deep Sleep", "Focus", "Study", "Nature"]
PLACES = ["Village Garden", "Village Morning", "Quiet Village", "Village Courtyard", "Peaceful Village", "Village Rooftop", "Village Fields"]

bird = BIRDS[(day_num * 3 + 1) % len(BIRDS)]
mood = MOODS[(day_num * 7 + 2) % len(MOODS)]
place = PLACES[(day_num * 5 + 3) % len(PLACES)]

title = f"8 Hours {bird} {mood} Sounds in {place} | Day {day_num} | Relax, Sleep, Study"
desc = f"""Enjoy 8 hours of {mood.lower()} {bird.lower()} sounds from a {place.lower()}.

Today's soundscape - Day {day_num} of 365 - was recorded by me on {today_str} in my own garden.

Perfect for sleep, study, work, meditation and focus.

Subscribe for daily relaxing nature sounds.

Sounds: 100% Original Recording by me. Images: My Own Photo.

#BirdSounds #Relaxing #Nature #Sleep #Focus #BirdChirping #Day{day_num}"""

# --- PHOTO - TUMHARI APNI ---
print("Tumhari apni photo lag rahi hai...")
if not os.path.exists("daily-pic.jpg"):
    print("CRITICAL: daily-pic.jpg nahi mili!")
    exit(1)

shutil.copy("daily-pic.jpg", "bg.jpg")

from PIL import Image, ImageDraw, ImageFont
img = Image.open("bg.jpg").convert("RGB")
img = img.resize((1280, 720))
draw = ImageDraw.Draw(img)
draw.rectangle([0, 570, 1280, 720], fill=(0, 0, 0))
try:
    f1 = ImageFont.truetype("DejaVuSans-Bold.ttf", 54)
    f2 = ImageFont.truetype("DejaVuSans.ttf", 27)
except:
    f1 = ImageFont.load_default()
    f2 = ImageFont.load_default()
draw.text((35, 585), f"8 Hours {bird} Sounds", fill=(255, 255, 255), font=f1)
draw.text((35, 650), f"{mood} | Relax, Sleep, Study", fill=(255, 220, 100), font=f2)
img.save("bg.jpg")
print("Thumbnail tayyar! Tumhari Photo + Title!")

# --- AUDIO - TUMHARI APNI RECORDING .aac ---
print("Tumhari apni recording se 8 ghante ban rahe hain...")
if not os.path.exists("daily-birds.aac"):
    print("CRITICAL: daily-birds.aac nahi mili!")
    exit(1)

subprocess.run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", "daily-birds.aac", "-t", "28800", "-c:a", "aac", "-b:a", "128k", "full_8h.m4a"], check=True)
print("8 ghante ka loop tayyar! Tumhari awaz!")

# --- Video ---
print("Video ban rahi hai...")
cmd_video = [
    "ffmpeg", "-y",
    "-loop", "1", "-framerate", "1", "-i", "bg.jpg",
    "-i", "full_8h.m4a",
    "-map", "0:v", "-map", "1:a",
    "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-crf", "28",
    "-r", "1", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "128k",
    "-t", "28800",
    "-movflags", "+faststart",
    "final_video.mp4"
]
subprocess.run(cmd_video, check=True)
print("Video tayyar!")

# --- YouTube Upload ---
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

creds = Credentials.from_authorized_user_file("token.json", ["https://www.googleapis.com/auth/youtube.upload"])
youtube = build("youtube", "v3", credentials=creds)
request = youtube.videos().insert(
    part="snippet,status",
    body={"snippet": {"title": title, "description": desc, "tags": ["birds sounds", "relaxing", "nature", "sleep"], "categoryId": "10"}, "status": {"privacyStatus": "public"}},
    media_body=MediaFileUpload("final_video.mp4", chunksize=-1, resumable=True)
)
request.execute()
print("Upload ho gaya!")

with open("state.json", "w") as f:
    json.dump({"last_date": today_str}, f)
