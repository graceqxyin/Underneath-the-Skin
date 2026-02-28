# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define Heart = Character("Heart", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Lungs = Character("Lungs", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Liver = Character("Liver", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Stomach = Character("Stomach", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Brain = Character("Brain", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Kidneys = Character("Kidneys", what_slow_cps=20, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Intestines = Character("Intestine", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)

image bg zoom_in_body:
    At("bg sammydying1")
    pause 0.3

image heartimg:
    zoom 0.80
    At("jaehrim")
    yalign 0.98
    xalign 0.05
    xzoom -1.0
screen Heart:
    modal False
    zorder 101
    image "heartimg"

init python:
    import random
    y_rand = random.uniform(0.25, 0.75)
    x_rand = random.uniform(0.25, 0.75)
    y_rand2 = random.uniform(0.25, 0.75)
    x_rand2 = random.uniform(0.25, 0.75)
    y_rand3 = random.uniform(0.25, 0.75)
    x_rand3 = random.uniform(0.25, 0.75)
    y_rand4 = random.uniform(0.25, 0.75)
    x_rand4 = random.uniform(0.25, 0.75)

screen target1:
    modal True
    imagebutton:
        yalign y_rand
        xalign x_rand
    
screen target2:
    modal True
    imagebutton:
        yalign y_rand2
        xalign x_rand2

screen target3:
    modal True
    imagebutton:
        yalign y_rand3
        xalign x_rand3

screen target4:
    modal True
    imagebutton:
        yalign y_rand4
        xalign x_rand4



label start:
    
    "testing"
    "[y_rand] and [x_rand]"
    "and"
    "[y_rand2] and [x_rand2]"

    Stomach "Holy crap, I think the intestines are done for now."
    Intestines "..."
    Liver "It's spreading. The corruption."
    pause 1.0
    Heart "Are the Intestines... dead?"
    Stomach "Yeah, I think so."
    pause 1.0
    Heart "HOLY CRAP THEY'RE DEAD"
    Stomach "Yeah, that's what I said! 10 seconds ago!"
    Stomach "We should probably, like, do something about this?"
    Stomach "Preferably, like, right now?"
    Heart "Ok, well, if you poke a hole into yourself then the hydrochloric acid should melt the Intestines right?"
    Stomach "Are you serious?"
    Stomach "Doing that would basically kill me."
    Stomach "Im {i}right{/i} beside the corruption."
    Heart "No, but, doing that would stop infection actually"
    Stomach "It's going to {i}kill{i} me."

    Heart "We need to stop it though."
    Heart "If you're not gonna do it yourself, I'll order the white blood cells to break open your walls."
    Stomach "Hell, let's see you try."
    Heart "Liver! Release your pent up toxin into the stomach."
    Heart "...Please."
    menu:
        "As you wish":
            jump minigame
        "Let's put a stop to the infighting":
            jump part2

label part2:
    Stomach "Wait, stop! We can figure something out right?"
    Stomach "Kidneys, say something!"
    Stomach "This heart bastard is trying to kill both of us here!"
    Kidneys "..."
    Stomach "Kidneys...?"

    Lungs "Oh my days..."
    Lung "Kidneys, are you infected?"

    Kidneys "..........maybe"
    Heart "Yeah, ok, definitely killing Kidneys, Liver, hurry up."
    Stomach "Hold on, wait a moment, aren't we going too fast?"
    Stomach "Like the Kidneys are still conscious, unlike the Intestines."
    Stomach "Can't we save them?"

    #Screen shakes and zooms out, Liolite wakes up, eyes half-lided
    Liolite "So noisy..."
    Liolite "....uuuuuuhhg..."
    pause 2.0
    Liolite "antidote..."
    "<i>...huff...huff...<i>"

    Stomach "Antidote! We're saved!"
    Lungs "Oh thank goodness, it was getting messy"

    "<i>Cough... cough cough...<i>"
    #Liolite falls unconscious again
    #zoom into the body once more

    Stomach "NO! GET UP!"
    Stomach "DANG IT! YOU CAN'T DIE NOW!"
    Lungs "No, wait, she's totally gonna get back up!"

    "<i>The body does not get back up<i>"

    Stomach "BRAIN! Wake the body up right now!"

    #brain unresponsive

    Heart "He won't respond."
    Heart "Lost too much blood, remember?"
    pause 1.0
    Heart "In any case, getting rid of the stomach would stop the infection spreading any further."
    Heart "All in favour of getting rid of the stomach (again), say aye!"
    menu:
        "Aye!":
            jump yes_route
        "...":
            jump no_route
    
label no_route:
    Heart "Liver, Lungs, what's with the silence?"
    Heart "There's no way right."
label yes_route:
    Lungs ".....I'm sorry, aye."
    #sfx stomach explosion
    Liver "She's really gone."
    Heart "There's no time to waste, you need to help me out of here."

    return

label minigame:
    #targets pop up, and you shoot them, then they explode
    scene ThroneRoomWithKing_medium at Zoom

