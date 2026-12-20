
import urllib.request
import re

BASE_URL = "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/"

SOURCES = {
    "Tyrkiske": "tr.m3u",
    "Danske": "dk.m3u",
    "Internationale": "gb.m3u",
}

playlist = ["#EXTM3U"]
seen = set()

for group, filename in SOURCES.items():
    print("Henter:", group)

    url = BASE_URL + filename

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "My-IPTV"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        content = response.read().decode("utf-8-sig")

    lines = content.splitlines()
    current_info = None

    for line in lines:
        line = line.strip()

        if line.startswith("#EXTINF:"):
            current_info = line

        elif line.startswith("http") and current_info:
            stream = line

            if stream in seen:
                current_info = None
                continue

            seen.add(stream)

            current_info = re.sub(
                r'group-title="[^"]*"',
                f'group-title="{group}"',
                current_info
            )

            if 'group-title=' not in current_info:
                current_info = current_info.replace(
                    ",",
                    f' group-title="{group}",',
                    1
                )

            playlist.append(current_info)
            playlist.append(stream)
            current_info = None

with open("playlist.m3u", "w", encoding="utf-8") as file:
    file.write("\n".join(playlist) + "\n")

print("Færdig! Antal kanaler:", len(seen))
