from player import Player

def main():
    # 1. Create a Player object
    my_player = Player()

    # 2. Load some media from JSON
    json_file = "base_data.json"  # or "insert_data.json" etc.
    my_player.loadFromJson(json_file)

    # 3. Test basic operations
    print("Playing the current media:")
    my_player.play()  # Should play the first item in the playlist

    # 4. Move to the next media
    if my_player.next():
        print("\nMoved to next media. Now playing:")
        my_player.play()
    else:
        print("\nAlready at the end of the playlist or empty playlist.")

    # 5. Show how to reset to the beginning and play all forward
    my_player.resetCurrentMediaNode()
    print("\nPlay entire playlist forward:")
    my_player.playForward()

    # 6. Play entire playlist backward
    print("\nPlay entire playlist backward:")
    my_player.playBackward()

if __name__ == "__main__":
    main()
