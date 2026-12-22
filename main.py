import datetime, os, json, subprocess, shutil, random, time

today = datetime.date.today()
today_str = str(today)
day_num = today.timetuple().tm_yday

# --- 1. 11 PM WAIT - Is se pehle start nahi hoga ---
now = datetime.datetime.now()
start_time = now.replace(hour=23, minute=0, second=0, microsecond=0)
if now < start_time:
    wait_sec = int((start_time - now).total_seconds())
    print(f"Abhi {now.strftime('%I:%M %p')} hai, 11 PM tak wait kar raha hun ({wait_sec} second)...")
    time.sleep(wait_sec)
    print("11 PM ho gaya, video banna start!")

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

# --- 2. RANDOM DURATION - 8 ghante + random second ---
random_sec = random.randint(1, 59)
DURATION = 28800 + random_sec
print(f"Aaj ki duration: {DURATION} second (8 ghante + {random_sec} sec)")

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

subprocess.run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", "daily-birds.aac", "-t", str(DURATION), "-c:a", "aac", "-b:a", "128k", "full_8h.m4a"], check=True)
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
    "-t", str(DURATION),
    "-movflags", "+faststart",
    "final_video.mp4"
]
subprocess.run(cmd_video, check=True)
print("Video tayyar!")

# --- YouTube Upload ---
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

# --- 3. KAL SUBAH 6 AM PAKISTAN TIME PAR PUBLIC ---
# 6 AM Pakistan = 1 AM UTC
tomorrow = today + datetime.timedelta(days=1)
publish_at = f"{tomorrow}T01:00:00Z"
print(f"Upload hoga, Public hoga kal 6 AM par: {publish_at}")

creds = Credentials.from_authorized_user_file("token.json", ["https://www.googleapis.com/auth/youtube.upload"])
youtube = build("youtube", "v3", credentials=creds)
request = youtube.videos().insert(
    part="snippet,status",
    body={"snippet": {"title": title, "description": desc, "tags": ["birds sounds", "relaxing", "nature", "sleep"], "categoryId": "10"}, "status": {"privacyStatus": "private", "publishAt": publish_at}},
    media_body=MediaFileUpload("final_video.mp4", chunksize=-1, resumable=True)
)
request.execute()
print("Upload ho gaya! Kal 6 AM par khud Public ho jayegi!")

with open("state.json", "w") as f:
    json.dump({"last_date": today_str}, f)
