# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define Heart = Character("Heart", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Lungs = Character("Lungs", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Liver = Character("Liver", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Stomach = Character("Stomach", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Brain = Character("Brain", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Kidneys = Character("Kidneys", what_slow_cps=20, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Intestines = Character("Intestines", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define n = Character(" ", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)
define Liolite = Character("Liolite", what_slow_cps=50, who_color="#000000", what_font="fonts/BpmfIansui-Regular.ttf", who_font="fonts/BpmfIansui-Regular.ttf", what_size=50, who_size=60)

default targets_shot = 0

image bg zoom_in_body:
    At("bg liolite")
    zoom 1.0
    xpos 0.5
    ypos 1.0
    easeout 2.5 zoom 2.0 xpos 0.8 ypos 1.1
    pause 0.5
    At("bg meat")
    zoom 1.2
    xpos 0.5
    ypos 1.0

image bg zoom_out_body:
    At("BG OTHER_BG")
    zoom 1.0
    easeout 0.5 zoom 0.5
    At("1st bg")

image heartnormal:
    At("heart normal")
    zoom 1.5
screen heartNormal:
    modal False
    zorder 99
    image "heartnormal"

image heartangry:
    At("heart angry")
    zoom 1.5
screen heartAngry:
    modal False
    zorder 99
    image "heartangry"

image heartbegging:
    At("heart begging")
    zoom 1.5
screen heartBegging:
    modal False
    zorder 99
    image "heartbegging"

image hearthappy:
    At("heart happy")
    zoom 1.5
screen heartHappy:
    modal False
    zorder 99
    image "hearthappy"

image heartscared:
    At("heart scared")
    zoom 1.5
screen heartScared:
    modal False
    zorder 99
    image "heartscared"

image brainnormal:
    At("brain normal")
    zoom 1.5
screen brainNormal:
    modal False
    zorder 99
    image "brain normal"   

image stomachnormal:
    At("stomach normal")
    zoom 1.5
screen stomachNormal:
    modal False
    zorder 99
    image "stomachnormal"

image stomachangry:
    At("stomach angry")
    zoom 1.5
screen stomachAngry:
    modal False
    zorder 99
    image "stomachangry"

image lungsscared:
    At("lungs worried")
    zoom 1.5
screen lungsWorried:
    modal False
    zorder 99
    image "lungsscared"

image lungsnormal:
    At("lungs normal")
    zoom 1.5
screen lungsNormal:
    modal False
    zorder 99
    image "lungsnormal"

image livernormal:
    At("liver normal")
    zoom 1.5
screen liverNormal:
    modal False
    zorder 99
    image "liver normal"

image kidneysnormal:
    At("kidneys normal")
    zoom 1.5
screen kidneysNormal:
    modal False
    zorder 99
    image "kidneysnormal"

image intestinesnormal:
    At("intestines normal")
    zoom 1.5
screen intestinesNormal:
    modal False
    zorder 99
    image "intestinesnormal"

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

#xpos 0
#easin 5 xpos 0.2

image aim:
    zoom 2
    At("aim_img.png")

image aim_dark:
    zoom 2
    At("aim_img_dark.png")

image splat:
    zoom 2
    At("splat_img.png")

default button1_clicked = False
default button2_clicked = False
default button3_clicked = False
default button4_clicked = False

screen target1:
    modal True
    imagebutton:
        yalign y_rand
        xalign x_rand
        if button1_clicked:
            sensitive False
            idle "splat"
            #at splat
        else:
            sensitive True
            idle "aim"
            hover "aim_dark"
        action [SetVariable("button1_clicked", True)]

screen target2:
    modal True
    imagebutton:
        yalign y_rand2
        xalign x_rand2
        if button2_clicked:
            sensitive False
            idle "splat"
            #at splat
        else:
            sensitive True
            idle "aim"
            hover "aim_dark"
        action [SetVariable("button2_clicked", True)]

screen target3:
    modal True
    imagebutton:
        yalign y_rand3
        xalign x_rand3
        if button3_clicked:
            sensitive False
            idle "splat"
            #at splat
        else:
            sensitive True
            idle "aim"
            hover "aimg_dark"
        action [SetVariable("button3_clicked", True)]

screen target4:
    modal True
    imagebutton:
        yalign y_rand4
        xalign x_rand4
        if button4_clicked:
            sensitive False
            idle "splat"
            #at splat
        else:
            sensitive True
            idle "aim"
            hover "aim"
        action [SetVariable("button4_clicked", True)]



label start:
    scene bg black with fade
    scene bg liolite with fade
    pause 3.0
    scene bg zoom_in_body
    pause 4.5
    show intestinesnormal at left
    pause 2.0
    show stomachnormal at right
    Stomach "Holy crap, I think the intestines are done for now."
    Intestines "..."
    hide stomachnormal
    show livernormal at right
    Liver "It's spreading. The corruption."
    window hide
    pause 1.0
    hide intestinesnormal
    show heartnormal at left
    Heart "Are the Intestines... dead?"
    hide livernormal
    show stomachnormal at right
    Stomach "Yeah, I think so."
    window hide
    pause 1.0
    hide heartnormal
    show heartscared at left
    Heart "HOLY CRAP THEY'RE DEAD"
    hide stomachnormal
    show stomachangry at right
    
    Stomach "Yeah, that's what I said! 10 seconds ago!"
    hide stomachangry
    show stomachnormal at right
    Stomach "We should probably, like, do something about this?"
    Stomach "Preferably right now?"
    hide heartscared
    show heartnormal at left
    Heart "Ok, well, if you poke a hole into yourself then the hydrochloric acid should melt the Intestines right?"
    window hide
    pause 1.0
    hide stomachnormal
    show stomachangry at right
    Stomach "Are you serious?"
    Stomach "Doing that would basically kill me."
    Stomach "I'm {i}right{/i} beside the corruption."
    hide heartnormal
    show heartangry at left
    Heart "No, but, doing that would stop infection actually."
    Stomach "It's going to {i}kill{i} me."
    window hide
    pause 1.0
    hide heartangry 
    show heartnormal at left
    Heart "We need to stop it though."
    Heart "If you're not gonna do it yourself, I'll order the white blood cells to break open your walls."
    hide stomachangry
    show stomachnormal at right
    Stomach "Hell, let's see you try."
    hide heartnormal
    show heartangry at left
    Heart "Liver! Release your pent up toxin into the stomach."
    window hide
    pause 1.0
    hide heartangry
    show heartbegging at left
    Heart "...Please."
    hide stomachnormal
    show livernormal at right
    pause 1.0
    Liver "How about let's put a stop to the infighting instead."
    jump part2

label minigame:
    #targets pop up, and you shoot them, then they explode
    show screen target1
    show screen target2
    show screen target3
    show screen target4
    jump check

label check:
    pass

label part2:
    pause 2.0
    scene bg meat:
        zoom 1.2
    show stomachnormal at right
    Stomach "Wait, stop! We can figure something out right?"
    hide stomachnormal
    show stomachangry at right
    Stomach "Kidneys, say something!"
    Stomach "This heart bastard is trying to kill both of us here!"
    show kidneysnormal at left:
        xzoom -1.0
    Kidneys "..."
    hide stomachangry
    show stomachnormal at right 
    Stomach "Kidneys...?"

    hide stomachnormal
    show lungsnormal at right
    Lungs "Oh my days..."
    hide lungsnormal
    show lungsscared at right
    Lungs "Kidneys, are you infected?"

    Kidneys "..........maybe"
    hide kidneysnormal
    show heartnormal at left
    Heart "Yeah, ok, definitely killing Kidneys, Liver, hurry up."
    hide lungsscared
    show stomachangry at right
    Stomach "Hold on, wait a moment, aren't we going too fast?"
    hide stomachangry
    show stomachnormal at right
    Stomach "Like the Kidneys are still conscious, unlike the Intestines."
    Stomach "Can't we save them?"
    window hide
    pause 1.0

label part3:
    scene bg black with fade
    pause 1.0
    scene bg liolite with fade
    pause 1.0
    Liolite "{cps=20}So noisy..."
    Liolite "{cps=30}....uuuuuuhhg..."
    window hide
    pause 2.0
    Liolite "...antidote..."
    window hide
    pause 1.0
    scene bg antidote with fade
    n "{i}...huff...huff..."
    window hide
    pause 1.0
    Stomach "Antidote! We're saved!"
    Lungs "Oh thank goodness, it was getting messy in here."

    n "{i}Cough... cough cough..."
    window hide
    pause 1.0
    #Liolite falls unconscious again
    #zoom into the body once more
    scene bg zoom_in_body with fade
    pause 3.5
    show stomachangry at right
    Stomach "NO! GET UP!"
    Stomach "DANG IT! YOU CAN'T DIE NOW!"
    show lungsnormal at left:
        xzoom -1.0
    Lungs "No, wait, she's totally gonna get back up!"

    n "{i}The body does not get back up"
    hide stomachangry
    show stomachnormal at right
    Stomach "BRAIN! Wake the body up right now!"
    window hide
    pause 1.0

    hide lungsnormal
    show heartnormal at left
    Heart "He won't respond."
    Heart "Lost too much blood, remember?"
    window hide
    pause 1.0
    hide heartnormal
    show hearthappy at left
    Heart "In any case, piercing Stomach would stop the infection spreading any further."
    Heart "All in favour, say aye!"
    menu:
        "Aye!":
            jump aye
        "...":
            jump silence


label silence: 
    pause 1.0
    show heartangry at left
    Heart "Liver, Lungs, what's with the silence?"
    window hide
    pause 1.0
    hide heartangry
    show heartnormal at left
    Heart "We {i}have{/i} to do this, you know?"
    window hide
    pause 1.0
    show lungsscared at right
    Lungs "I'm sorry Heart, I'll wake Brain up by constricting oxygen flow."
    Heart "Why? We don't need to involve her."
    #play sound "constriction.wav"
    hide lungsscared
    show brainnormal at right
    Brain "What the hell is happening?"
    hide heartnormal
    show livernormal at left:
        xzoom -1.0
    Liver "Infection. Got Intestines and Kidneys. Lungs is almost there."
    Brain "Well, that's no good."
    Brain "I think the body has an antidote, though I can't connect to the conscious half."
    hide livernormal
    show hearthappy at left
    Heart "That leaves us with only one option, no?"
    jump end


label aye:
    scene bg meat:
        zoom 1.2
    pause 1.0
    show lungsscared at right
    Lungs ".....I'm sorry, aye."
    jump end

label end:
    #scene bg meat
    window hide
    pause 1.0
    show hearthappy at left
    Heart "Liver, shoot it."
    scene bg black
    window hide
    pause 2.0
    scene bg meat with fade:
        zoom 2.0
    show lungsscared at right
    Lungs "I don't know if this is a good time to bring this up but..."
    Lungs "I inhaled some of the corrupted particles."
    window hide
    pause 0.5
    hide lungsscared
    show lungsnormal at right
    Lungs "It's not progressing very fast, but it's still progressing."
    show heartnormal at left
    Heart "Well."
    Heart "There's no point in saving this body then."
    Heart "Since more than half of us organs are corrupted now."
    Heart "Liver, would you mind holding still for a second?"
    menu:
        "Of course.":
            jump escape
        "Get off me.":
            jump escape

label escape:
    scene bg black with fade
    window hide
    pause 1.0
    #play sound squish
    #play sound schlorp
    Heart "Stop wiggling..."
    window hide
    pause 2.0
    #play sfx pierce
    scene bg pierce with hpunch
    pause 1.0
    scene bg black with fade
    pause 3.0

    

