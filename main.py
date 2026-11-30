import random, datetime, requests, os, json, subprocess, urllib.parse, time, math, wave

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

# --- 2. Title / Description ---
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

Sounds: From Xeno-canto - CC License, 100% Copyright Free. Images: AI Generated.

#BirdSounds #Relaxing #Nature #Sleep #Focus #BirdChirping #Day{day_num}"""

# --- 3. PHOTO - FIXED: Har dafa ALAG scene + ALAG seed ---
print("Bot AI se REAL photo bana raha hai...")
BASE_STYLE = "Ultra realistic real photograph, taken with Canon EOS R5 camera, 85mm lens, f/1.8, natural daylight, sharp detailed feathers, real bird eyes, soft green blurred background, wildlife photography, 8k photo, NOT cartoon, NOT illustration, NOT painting, NOT 3D, NOT anime"

# Har bird ke 3 ALAG scenes - har dafa random ek uthayega
BIRD_SCENES = {
    "Forest Birds": ["Two colorful wild birds sitting together on a mossy tree branch in a green forest, morning sunlight", "A flock of small birds flying over green forest at golden hour", "Colorful birds bathing in a small forest pond, sunlight through leaves"],
    "Morning Sparrow": ["A small brown house sparrow sitting on a wooden garden fence at sunrise, warm golden light", "Sparrow eating seeds on a garden stone, morning dew", "Two sparrows chirping on a tree branch in spring garden"],
    "Nightingale": ["A brown nightingale bird singing on a green branch, soft morning forest light, beak open", "Nightingale sitting on a mossy branch near a stream", "Nightingale in dense green forest, evening light"],
    "Canary": ["A bright yellow canary bird sitting on a perch near a sunny window, clear detailed feathers", "Yellow canary singing in a green garden, bright daylight", "Canary on a blooming flower branch, spring"],
    "Robin": ["A european robin with bright red breast sitting on a branch with green leaves, garden background", "Robin on snowy branch in winter garden", "Robin looking for worms on green lawn, morning"],
    "Dove": ["A white mourning dove sitting peacefully on a tree branch, soft daylight, calm garden", "Two white doves on a wooden fence, sunset", "Dove flying over green valley, blue sky"],
    "Parrot": ["A green and red macaw parrot sitting on a tropical branch, bright natural light", "Parrot eating fruit in tropical jungle", "Two parrots on a palm branch, sunny day"],
    "Cuckoo": ["A common cuckoo bird sitting on a high tree branch, green forest background", "Cuckoo calling from top of pine tree", "Cuckoo flying over green meadow"],
    "Owl": ["A barn owl with big round eyes sitting on a wooden branch, soft evening light", "Owl in dark forest, moonlight", "Owl sitting on old oak tree, autumn leaves"],
    "Finch": ["A colorful gouldian finch with red and yellow feathers sitting on a green branch, bright daylight", "Finch flock on a sunflower field", "Finch singing on a cherry blossom branch"],
}
scenes = BIRD_SCENES.get(bird, BIRD_SCENES["Forest Birds"])
rng_pic = random.Random(f"{today_str}-{bird}-{time.time()}")
scene = rng_pic.choice(scenes)
# Seed ab har dafa RANDOM - purani pic kabhi repeat nahi hogi
random_seed = random.randint(1, 999999999)
full_prompt = f"{scene}, {BASE_STYLE}, {mood.lower()} mood, unique photo"
encoded = urllib.parse.quote(full_prompt)
pic_url = f"https://image.pollinations.ai/prompt/{encoded}?width=1280&height=720&seed={random_seed}&model=flux&enhance=true&nologo=true"

photo_ok = False
for try_no in range(3):
    try:
        print(f"AI Photo Try {try_no+1}/3... Seed: {random_seed}")
        r = requests.get(pic_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=120)
        if r.status_code == 200 and len(r.content) > 30000:
            open("bg.jpg", "wb").write(r.content)
            print(f"AI REAL Photo tayyar! Bird: {bird} Scene: {scene[:40]}")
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

# --- 4. AUDIO - FIXED: XENO-CANTO SE 100% REAL AWAZ - NO COMPUTER SOUND ---
print("Bot Xeno-canto se 5 REAL awazein utha raha hai...")
# Xeno-canto ke liye Scientific / English naam
XENO_QUERY = {
    "Forest Birds": "birds chirping",
    "Morning Sparrow": "Passer domesticus",
    "Nightingale": "Luscinia megarhynchos",
    "Canary": "Serinus canaria",
    "Robin": "Erithacus rubecula",
    "Dove": "Streptopelia decaocto",
    "Parrot": "Psittacula krameri",
    "Cuckoo": "Cuculus canorus",
    "Owl": "Tyto alba",
    "Finch": "Fringilla coelebs",
}
xeno_q = XENO_QUERY.get(bird, "birds chirping")
bird_files = []

def download_xeno(query, count=5):
    files = []
    try:
        api_url = f"https://xeno-canto.org/api/2/recordings?query={urllib.parse.quote(query)}"
        resp = requests.get(api_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        data = resp.json()
        hits = data.get("recordings", [])
        print(f"Xeno-canto se {len(hits)} REAL awazein mili! Query: {query}")
        if not hits:
            return files
        # RANDOM 5 uthao - har dafa alag awaz
        rng = random.Random(f"{today_str}-{query}-{time.time()}")
        rng.shuffle(hits)
        selected = hits[:count]
        for i, hit in enumerate(selected):
            mp3_url = hit.get("file")
            if not mp3_url:
                continue
            if mp3_url.startswith("//"):
                mp3_url = "https:" + mp3_url
            print(f"Downloading {i+1}/5: {hit.get('en','bird')} - {hit.get('loc','')} - ID {hit.get('id')}")
            audio_data = requests.get(mp3_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=40).content
            if len(audio_data) < 5000:
                continue
            fname = f"bird_{i}.mp3"
            open(fname, "wb").write(audio_data)
            # Agar mp3 kharab ho to ffmpeg se fix karo
            subprocess.run(["ffmpeg", "-y", "-i", fname, "-c:a", "libmp3lame", "-q:a", "4", f"bird_{i}_fixed.mp3"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if os.path.exists(f"bird_{i}_fixed.mp3") and os.path.getsize(f"bird_{i}_fixed.mp3") > 5000:
                os.replace(f"bird_{i}_fixed.mp3", fname)
            files.append(fname)
    except Exception as e:
        print(f"Xeno fail: {e}")
    return files

bird_files = download_xeno(xeno_q, 5)

# Agar Xeno se kam mili to dusri query try karo - LEKIN COMPUTER SOUND KABHI NAHI
if len(bird_files) < 3:
    print("Xeno se kam mili, dusri REAL query try ho rahi hai...")
    bird_files += download_xeno("birds chirping forest", 5 - len(bird_files))

if len(bird_files) < 3:
    print("Xeno se kam mili, Wikimedia se REAL awaz try ho rahi hai...")
    try:
        # Wikimedia Commons - Free REAL bird sounds
        wiki_urls = [
            "https://upload.wikimedia.org/wikipedia/commons/5/5f/Blackbird_song.ogg",
            "https://upload.wikimedia.org/wikipedia/commons/9/9a/Cuckoo.ogg",
        ]
        for i, u in enumerate(wiki_urls):
            if len(bird_files) >= 3:
                break
            d = requests.get(u, timeout=30).content
            open(f"bird_wiki_{i}.ogg", "wb").write(d)
            subprocess.run(["ffmpeg", "-y", "-i", f"bird_wiki_{i}.ogg", f"bird_{len(bird_files)}.mp3"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            bird_files.append(f"bird_{len(bird_files)}.mp3")
    except Exception as e:
        print(f"Wikimedia fail: {e}")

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

# --- 5. Video ---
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

# --- 6. YouTube Upload ---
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
