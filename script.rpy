# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define Heart = Character("Heart", what_slow_cps=50, who_color="#000000")
define Lungs = Character("Lungs", what_slow_cps=50, who_color="#000000")
define Liver = Character("Liver", what_slow_cps=50, who_color="#000000")
define Stomach = Character("Stomach", what_slow_cps=50, who_color="#00000")
define Brain = Character("Brain", what_slow_cps=50, who_color="#000000")
define Kidneys = Character("Kidneys", what_slow_cps=20, who_color="#000000")
define Intestines = Character("Intestine", what_slow_cps=50, who_color="#000000")



label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.
    Stomach "hi"
    Stomach "Holy crap, I think the intestines are done for now."
    Intestines "..."
    Liver "It's spreading. The corruption."
    pause 2.0
    Heart "Are the Intestines... dead?"
    Stomach "Yeah, I think so."
    pause 2.0
    Heart "HOLY CRAP THEY'RE DEAD"
    Stomach "Yeah, that's what I said! 10 seconds ago!"
    Stomach "We should probably, like, do something about this?"
    Stomach "Preferably, like, right now?"
    Heart "Ok, well, if you poke a hole into yourself then the hydrochloric acid should melt the Intestines right?"

    return

label minigame:

