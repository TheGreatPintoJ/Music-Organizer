import re
import argparse
from pathlib import Path
from mutagen.easyid3 import EasyID3
from mutagen.id3 import ID3NoHeaderError

global args

# Load file (handles files that don't have tags yet)
def example():
    try:
        audio = EasyID3("test.mp3")
    except ID3NoHeaderError:
        audio = EasyID3()

    # --- READING ---
    print("Artist:", audio.get("artist", ["Unknown"])[0])
    print("Album:", audio.get("album", ["Unknown"])[0])
    print("Track:", audio.get("tracknumber", ["0"])[0])

    # --- WRITING ---
    audio["artist"] = "The Beatles"
    audio["album"] = "Abbey Road"
    audio["title"] = "Come Together"
    audio["tracknumber"] = "1/17"  # Format can be "1" or "1/17"

    # Save changes to the file
    audio.save("song.mp3")

def renameFile(oldtitle, newtitle):
    path = Path(oldtitle)
    path.rename(newtitle)

def renameAll():
    pathlist = Path(args.path).glob('**/*.mp3')
    for path in pathlist:
        strpath = str(path)
        relative = strpath.replace(args.path, "")
        try:
            tags = EasyID3(strpath)
        except ID3NoHeaderError:
            print("Invalid MP3 file: "+strpath)
            continue
        title = tags.get("title", ["Unknown"])[0]
        artist = tags.get("artist", ["Unknown"])[0]
        album = tags.get("album", ["Unknown"])[0]
        # print(f"Path: {strpath} - \"{title}\" by {artist} in {album}")
        removing = [artist, album, "Official ", "Video", "Audio", "Music Video", "Lyric Video", "Visualizer", "-", "()", "[]", "\"\""]
        pattern = "|".join(map(re.escape, removing))
        title = re.sub(pattern, "", title)
        title = title.replace("  ", " ")
        title = re.sub(pattern, "", title)
        print(f"{relative} - New title: {title}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Organize via renaming")
    parser.add_argument("-p", "-d", "--path", required=True, help="Directory to organize")
    parser.add_argument("-f", "--format", required=True, help="Format to rename to - \"%artist%/%album%/%title%\"")
    parser.add_argument("--dry-run", required=False, help="Dry Run mode - only print changes, don't edit files")
    args = parser.parse_args()
    renameAll()
    