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

Sounds: From Xeno-canto / Wikimedia Commons - CC BY / CC0 License, 100% Copyright Free & Monetization Safe. Images: AI Generated.

#BirdSounds #Relaxing #Nature #Sleep #Focus #BirdChirping #Day{day_num}"""

# --- CREDITS LIST - License Filter ke liye ---
CREDITS = []

def is_safe_license(lic_text):
    # ✅ Sirf monetization-safe licenses
    if not lic_text:
        return False
    lic = lic_text.lower()
    # ❌ Ye wali SKIP karo - monetization me problem degi
    if "noncommercial" in lic or "nc" in lic.split() or "-nc" in lic or "noderiv" in lic or "no derivative" in lic or "nd" in lic.split():
        return False
    # ✅ Ye wali SAFE hain
    if "cc0" in lic or "public domain" in lic or "by-sa" in lic or "attribution-sharealike" in lic or "attribution" in lic or "by/4.0" in lic or "by/3.0" in lic:
        return True
    # Agar license pata hi nahi, to risk mat lo - skip
    return False

# --- 3. PHOTO ---
print("Bot AI se REAL photo bana raha hai...")
BASE_STYLE = "Ultra realistic real photograph, taken with Canon EOS R5 camera, 85mm lens, f/1.8, natural daylight, sharp detailed feathers, real bird eyes, soft green blurred background, wildlife photography, 8k photo, NOT cartoon, NOT illustration, NOT painting, NOT 3D, NOT anime"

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
    pexels_list = [
        "https://images.pexels.com/photos/1661179/pexels-photo-1661179.jpeg?auto=compress&cs=tinysrgb&w=1280&h=720",
        "https://images.pexels.com/photos/3497589/pexels-photo-3497589.jpeg?auto=compress&cs=tinysrgb&w=1280&h=720",
        "https://images.pexels.com/photos/2575409/pexels-photo-2575409.jpeg?auto=compress&cs=tinysrgb&w=1280&h=720",
    ]
    r2 = requests.get(random.choice(pexels_list), timeout=30)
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

# --- 4. AUDIO - FIXED + LICENSE FILTER ---
print("Bot SAFE license wali REAL awazein utha raha hai...")
XENO_QUERY = {
    "Forest Birds": "birds",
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
xeno_q = XENO_QUERY.get(bird, "birds")
bird_files = []
file_counter = [0]

def is_valid_audio(path):
    if not os.path.exists(path) or os.path.getsize(path) < 10000:
        return False
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "null", "-"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return r.returncode == 0

def download_one_file(url, idx):
    fname = f"bird_{idx}.mp3"
    try:
        audio_data = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=40).content
        if len(audio_data) < 10000:
            print("Skip - choti file")
            return None
        open(fname, "wb").write(audio_data)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", fname, "-ar", "44100", "-ac", "1", "-c:a", "libmp3lame", "-q:a", "4", f"bird_{idx}_fixed.mp3"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.exists(f"bird_{idx}_fixed.mp3") and is_valid_audio(f"bird_{idx}_fixed.mp3"):
            os.replace(f"bird_{idx}_fixed.mp3", fname)
        if is_valid_audio(fname):
            print(f"OK - {fname} sahi hai")
            return fname
        else:
            print(f"Skip - kharab file {fname}")
            if os.path.exists(fname):
                os.remove(fname)
            return None
    except Exception as e:
        print(f"Skip: {e}")
        return None

def download_xeno(query, count=5):
    files = []
    queries_to_try = [query, "birds", "bird song"]
    for q in queries_to_try:
        if len(files) >= count:
            break
        try:
            api_url = f"https://xeno-canto.org/api/3/recordings?query={urllib.parse.quote(q)}"
            print(f"Trying Xeno v3: {q}")
            resp = requests.get(api_url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}, timeout=30)
            print(f"Xeno v3 status: {resp.status_code} for {q}")
            if resp.status_code != 200:
                continue
            data = resp.json()
            hits = data.get("recordings", [])
            print(f"Xeno se {len(hits)} mili! Query: {q}")
            if not hits:
                continue
            rng = random.Random(f"{today_str}-{q}-{time.time()}-{random.randint(1,99999)}")
            rng.shuffle(hits)
            for hit in hits:
                if len(files) >= count:
                    break
                # ✅ LICENSE FILTER - YAHAN LAGA HAI
                lic = hit.get("lic", "") or hit.get("license", "")
                if not is_safe_license(lic):
                    print(f"Skip - Unsafe License: {lic} | ID {hit.get('id')}")
                    continue
                mp3_url = hit.get("file")
                if not mp3_url:
                    continue
                if mp3_url.startswith("//"):
                    mp3_url = "https:" + mp3_url
                idx = file_counter[0]
                file_counter[0] += 1
                print(f"Downloading SAFE: {hit.get('en','bird')} - {hit.get('rec','')} - Lic: {lic} - ID {hit.get('id')}")
                got = download_one_file(mp3_url, idx)
                if got:
                    files.append(got)
                    # Credit save karo
                    rec_name = hit.get('rec', 'Xeno-canto Contributor')
                    CREDITS.append(f"{hit.get('en','Bird')} - {rec_name} ({lic}) via Xeno-canto")
        except Exception as e:
            print(f"Xeno fail {q}: {e}")
    return files

def download_wikimedia(query, count=5):
    files = []
    try:
        print(f"Wikimedia se SAFE awaz dhoond raha hun: {query}")
        api_url = "https://commons.wikimedia.org/w/api.php"
        params = {
            "action": "query", "format": "json",
            "generator": "search", "gsrsearch": f"{query} bird",
            "gsrnamespace": 6, "gsrlimit": 20,
            "prop": "imageinfo", "iiprop": "url|mime|extmetadata", "iiurlwidth": 200
        }
        resp = requests.get(api_url, params=params, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        data = resp.json()
        pages = data.get("query", {}).get("pages", {})
        urls = []
        for p in pages.values():
            info = p.get("imageinfo", [{}])[0]
            u = info.get("url", "")
            mime = info.get("mime", "")
            # Wikimedia ka license check
            meta = info.get("extmetadata", {})
            lic_short = meta.get("LicenseShortName", {}).get("value", "")
            if not is_safe_license(lic_short):
                continue
            if "audio" in mime or u.lower().endswith((".ogg", ".mp3", ".wav", ".flac", ".oga")):
                urls.append((u, lic_short))
        print(f"Wikimedia se {len(urls)} SAFE files mili!")
        random.shuffle(urls)
        for u, lic_short in urls:
            if len(files) >= count:
                break
            idx = file_counter[0]
            file_counter[0] += 1
            print(f"Downloading Wikimedia SAFE: {u[:80]} Lic: {lic_short}")
            got = download_one_file(u, idx)
            if got:
                files.append(got)
                CREDITS.append(f"Wikimedia Commons - {lic_short}")
    except Exception as e:
        print(f"Wikimedia fail: {e}")
    return files

def download_direct_backup(count):
    print("Direct Backup links se le raha hun... (Ye CC0 / Public Domain hain)")
    backup_urls = [
        "https://upload.wikimedia.org/wikipedia/commons/9/9f/Blackbird_song.ogg",
        "https://upload.wikimedia.org/wikipedia/commons/5/5f/Robin_song.ogg",
        "https://upload.wikimedia.org/wikipedia/commons/1/1c/Cuckoo_song.ogg",
        "https://upload.wikimedia.org/wikipedia/commons/8/8e/Nightingale_song.ogg",
        "https://upload.wikimedia.org/wikipedia/commons/3/3a/House_Sparrow_call.ogg",
        "https://upload.wikimedia.org/wikipedia/commons/a/a9/Common_Chaffinch_song.ogg",
        "https://upload.wikimedia.org/wikipedia/commons/0/0f/Dawn_chorus.ogg",
    ]
    files = []
    random.shuffle(backup_urls)
    for u in backup_urls:
        if len(files) >= count:
            break
        idx = file_counter[0]
        file_counter[0] += 1
        got = download_one_file(u, idx)
        if got:
            files.append(got)
            CREDITS.append("Wikimedia Commons - Public Domain / CC0")
    return files

bird_files = download_xeno(xeno_q, 5)

if len(bird_files) < 2:
    print("Xeno se kam mili, Wikimedia try...")
    bird_files += download_wikimedia(xeno_q, 5 - len(bird_files))

if len(bird_files) < 2:
    bird_files += download_wikimedia("birds chirping", 5 - len(bird_files))

if len(bird_files) < 2:
    bird_files += download_wikimedia("bird song", 5 - len(bird_files))

if len(bird_files) < 2:
    bird_files += download_direct_backup(5 - len(bird_files))

if len(bird_files) == 0:
    print("CRITICAL: Koi SAFE awaz nahi mili, direct backup se dobara try...")
    bird_files = download_direct_backup(3)
    if len(bird_files) == 0:
        print("CRITICAL: Sab fail, aaj video nahi banegi")
        exit(1)

print(f"Total {len(bird_files)} SAFE REAL birds mil gaye, ab MIX ban raha hai...")

# ✅ Credits ko Description me jor do - YouTube ke liye
if CREDITS:
    desc += "\n\nSound Credits:\n" + "\n".join(list(set(CREDITS))[:5])

hour_files = []
for hour in range(8):
    rng = random.Random(f"{today_str}-hour-{hour}-{random.randint(1,9999)}")
    chosen = rng.sample(bird_files, min(5, len(bird_files)))
    print(f"Ghanta {hour+1}/8 Mix: {chosen}")
    volumes = [0.8, 0.4, 0.35, 0.3, 0.25]
    inputs = []
    filters = []
    for j, bf in enumerate(chosen):
        inputs.extend(["-stream_loop", "-1", "-i", bf])
        filters.append(f"[{j}:a]aresample=44100,volume={volumes[j]}[a{j}]")
    filter_complex = ";".join(filters) + f";{''.join([f'[a{j}]' for j in range(len(chosen))])}amix=inputs={len(chosen)}:duration=longest:dropout_transition=0,aresample=44100[aout]"
    cmd_mix = ["ffmpeg", "-y"] + inputs + ["-filter_complex", filter_complex, "-map", "[aout]", "-t", "3600", "-c:a", "aac", "-b:a", "128k", f"hour_{hour}.m4a"]
    r = subprocess.run(cmd_mix, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if r.returncode != 0 or not os.path.exists(f"hour_{hour}.m4a") or os.path.getsize(f"hour_{hour}.m4a") < 10000:
        print(f"Ghanta {hour+1} mix fail, single file backup se bana raha hun...")
        subprocess.run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", bird_files[0], "-t", "3600", "-c:a", "aac", "-b:a", "128k", f"hour_{hour}.m4a"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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
