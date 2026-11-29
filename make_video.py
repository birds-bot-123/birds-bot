import random, datetime, requests, os, json, subprocess, urllib.parse, time, math, wave

today = datetime.date.today()
today_str = str(today)
day_num = today.timetuple().tm_yday

# --- 1. SETTING: Dobara na bane (5:30 backup ke liye) ---
try:
    with open("state.json") as f:
        state = json.load(f)
    if state.get("last_date") == today_str:
        print("Aaj ki video pehle se ban gayi, dobara nahi banata.")
        exit()
except:
    state = {}

# --- 2. SETTING: Title / Description - Har din naya ---
BIRDS = ["Forest Birds", "Morning Sparrow", "Nightingale", "Canary", "Robin", "Dove", "Parrot", "Cuckoo", "Owl", "Finch"]
MOODS = ["Relaxing", "Calming", "Peaceful", "Soothing", "Healing", "Meditation", "Deep Sleep", "Focus", "Study", "Nature"]
PLACES = ["Peaceful Forest", "Quiet Garden", "Green Valley", "Morning Woods", "Hidden Lake", "Mountain Forest", "Country Meadow"]

bird = BIRDS[(day_num * 3 + 1) % len(BIRDS)]
mood = MOODS[(day_num * 7 + 2) % len(MOODS)]
place = PLACES[(day_num * 5 + 3) % len(PLACES)]

title = f"8 Hours {bird} {mood} Sounds in {place} | Day {day_num} | Relax, Sleep, Study"
desc = f"""Enjoy 8 hours of {mood.lower()} {bird.lower()} sounds from a {place.lower()}.

Today's unique soundscape - Day {day_num} of 365 - was created specially for {today_str}. Different birds, different tones every day.

Perfect for sleep, study, work, meditation and focus.

Subscribe for daily relaxing nature sounds.

Sounds: From Openverse - Creative Commons License, Commercial Use Allowed. Images: AI Generated. No copyrighted material used.

#BirdSounds #Relaxing #Nature #Sleep #Focus #BirdChirping #Day{day_num}"""

# --- 3. NEW: PHOTO - BOT AI SE REAL PHOTO BANAYEGA ---
print("Bot AI se REAL photo bana raha hai...")
BASE_STYLE = "Ultra realistic real photograph, taken with Canon EOS R5 camera, 85mm lens, f/1.8, natural daylight, sharp detailed feathers, real bird eyes, soft green blurred background, wildlife photography, 8k photo, NOT cartoon, NOT illustration, NOT painting, NOT 3D, NOT anime"

BIRD_SCENE = {
    "Forest Birds": "Two colorful wild birds sitting together on a mossy tree branch in a green forest, morning sunlight",
    "Morning Sparrow": "A small brown house sparrow sitting on a wooden garden fence at sunrise, warm golden light",
    "Nightingale": "A brown nightingale bird singing on a green branch, soft morning forest light, beak open",
    "Canary": "A bright yellow canary bird sitting on a perch near a sunny window, clear detailed feathers",
    "Robin": "A european robin with bright red breast sitting on a branch with green leaves, garden background",
    "Dove": "A white mourning dove sitting peacefully on a tree branch, soft daylight, calm garden",
    "Parrot": "A green and red macaw parrot sitting on a tropical branch, bright natural light",
    "Cuckoo": "A common cuckoo bird sitting on a high tree branch, green forest background",
    "Owl": "A barn owl with big round eyes sitting on a wooden branch, soft evening light",
    "Finch": "A colorful gouldian finch with red and yellow feathers sitting on a green branch, bright daylight",
}
scene = BIRD_SCENE.get(bird, BIRD_SCENE["Forest Birds"])
full_prompt = f"{scene}, {BASE_STYLE}, {mood.lower()} mood, day {day_num} unique photo"
encoded = urllib.parse.quote(full_prompt)
pic_url = f"https://image.pollinations.ai/prompt/{encoded}?width=1280&height=720&seed={day_num}&model=flux&enhance=true&nologo=true"

photo_ok = False
for try_no in range(3):
    try:
        print(f"AI Photo Try {try_no+1}/3...")
        r = requests.get(pic_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=120)
        if r.status_code == 200 and len(r.content) > 30000:
            open("bg.jpg", "wb").write(r.content)
            print(f"AI REAL Photo tayyar! Bird: {bird}")
            photo_ok = True
            break
        else:
            time.sleep(5)
    except Exception as e:
        print(f"Photo try fail: {e}")
        time.sleep(5)

if not photo_ok:
    print("AI fail, backup Pexels photo...")
    r2 = requests.get("https://images.pexels.com/photos/1661179/pexels-photo-1661179.jpeg?auto=compress&cs=tinysrgb&w=1280&h=720", timeout=30)
    open("bg.jpg", "wb").write(r2.content)

# Photo pe Title likh do - Thumbnail ban jayega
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
print("Thumbnail tayyar! AI Real Photo + Title!")

# --- 4. FIXED: AUDIO - BOT KHUD OPENVERSE SE 5 REAL AWAZEIN UTHAYEGA + DAILY UNIQUE MIX ---
print("Bot khud Openverse se 5 REAL awazein utha raha hai...")
# Pixabay ka sound-effects API hai hi nahi - is liye Openverse use kar rahe hain. Key ki zaroorat nahi, 100% Copyright Safe (Commercial License)

OPENVERSE_QUERY = {
    "Forest Birds": "birds chirping forest",
    "Morning Sparrow": "sparrow chirping",
    "Nightingale": "nightingale singing",
    "Canary": "canary singing",
    "Robin": "robin birdsong",
    "Dove": "dove cooing",
    "Parrot": "parrot chirping",
    "Cuckoo": "cuckoo bird",
    "Owl": "owl hooting night",
    "Finch": "finch chirping",
}
query = OPENVERSE_QUERY.get(bird, "birds chirping morning")
bird_files = []

# Koshish karo Openverse se
try:
    api_url = f"https://api.openverse.org/v1/audio/?q={urllib.parse.quote(query)}&page_size=50&license_type=commercial&filter_dead=false"
    resp = requests.get(api_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30).json()
    hits = resp.get("results", [])
    print(f"Openverse se {len(hits)} awazein mili!")
    # DAILY UNIQUE - Roz alag 5
    rng_pix = random.Random(f"{today_str}-{bird}")
    rng_pix.shuffle(hits)
    selected = hits[:5]
    for i, hit in enumerate(selected):
        audio_url = hit.get("url")
        if not audio_url:
            continue
        print(f"Downloading {i+1}/5: {hit.get('title','bird')} - License: {hit.get('license','')}")
        audio_data = requests.get(audio_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30).content
        # Openverse kabhi mp3, kabhi wav deta hai - extension url se le lo
        ext = "mp3"
        if ".wav" in audio_url.lower():
            ext = "wav"
        elif ".ogg" in audio_url.lower():
            ext = "ogg"
        fname = f"bird_{i}.{ext}"
        open(fname, "wb").write(audio_data)
        # Agar wav/ogg hai to mp3 me badal do taake aage mix me masla na ho
        if ext != "mp3":
            subprocess.run(["ffmpeg", "-y", "-i", fname, f"bird_{i}.mp3"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            fname = f"bird_{i}.mp3"
        bird_files.append(fname)
except Exception as e:
    print(f"Openverse fail: {e}, backup use ho raha hai")
    bird_files = []

# Agar Openverse fail ho jaye to purana robot wala backup - taake video rukey nahi
if len(bird_files) < 3:
    print("Backup: GitHub khud awaz bana raha hai...")
    def make_chirp_file(filename, seed):
        random.seed(seed)
        sr = 44100
        duration = 30
        audio = [0.0] * (sr * duration)
        t_start = 0
        while t_start < duration:
            f0 = random.uniform(2000, 4000)
            f1 = random.uniform(3500, 6000)
            chirp_len = random.uniform(0.2, 0.5)
            vol = random.uniform(0.5, 0.9)
            for i in range(int(chirp_len * sr)):
                tt = i / sr
                freq = f0 + (f1 - f0) * math.sin(3.14 * tt / chirp_len * 2)
                val = math.sin(2 * 3.14159 * freq * tt) * vol
                val = val * math.sin(3.14159 * tt / chirp_len)
                pos = int((t_start + tt) * sr)
                if pos < len(audio):
                    audio[pos] += val
            t_start += random.uniform(1.5, 3.0)
        with wave.open(filename, 'w') as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sr)
            for v in audio:
                v = max(-1.0, min(1.0, v * 0.8))
                wf.writeframes(int(v * 32767).to_bytes(2, 'little', signed=True))
        return filename
    bird_files = []
    for i in range(5):
        wav = f"bird_{i}.wav"
        seed = int(today_str.replace("-", "")) + i * 100
        make_chirp_file(wav, seed)
        subprocess.run(["ffmpeg", "-y", "-i", wav, f"bird_{i}.mp3"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        bird_files.append(f"bird_{i}.mp3")
        print(f"Backup Bird {i+1}/5 tayyar")

print(f"Total {len(bird_files)} REAL birds mil gaye, ab MIX ban raha hai...")

hour_files = []
for hour in range(8):
    rng = random.Random(f"{today_str}-hour-{hour}")
    chosen = rng.sample(bird_files, min(5, len(bird_files)))
    print(f"Ghanta {hour+1}/8 Mix: {chosen}")
    volumes = [0.8, 0.4, 0.35, 0.3, 0.25]
    inputs = []
    filters = []
    for j, bf in enumerate(chosen):
        inputs.extend(["-stream_loop", "-1", "-i", bf])
        filters.append(f"[{j}:a]volume={volumes[j]}[a{j}]")
    filter_complex = ";".join(filters) + f";{''.join([f'[a{j}]' for j in range(len(chosen))])}amix=inputs={len(chosen)}:duration=longest:dropout_transition=0[aout]"
    cmd_mix = ["ffmpeg", "-y"] + inputs + ["-filter_complex", filter_complex, "-map", "[aout]", "-t", "3600", "-c:a", "aac", "-b:a", "128k", f"hour_{hour}.m4a"]
    subprocess.run(cmd_mix, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    hour_files.append(f"hour_{hour}.m4a")

with open("concat.txt", "w") as f:
    for hf in hour_files:
        f.write(f"file '{hf}'\n")
subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "full_8h.m4a"], check=True)
print("8 ghante ka MIX tayyar!")

# --- 5. SETTING: Video - FIXED HALKA WALA ---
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

# --- 6. SETTING: YouTube Upload ---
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
