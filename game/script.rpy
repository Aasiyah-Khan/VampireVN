# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Enzo")
define a = Character("Allistar")
define mr = Character("Mr. Lewis")
define y = Character("Me")
define q = Character("???")

# define some images
image EnzoTest = "EnzoTest.png"


# for how many times we tapped a dude
default tapCount = 0
# for interaction
default interactMode = False

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene black

    show text "Sunlight..." with dissolve
    pause 1.0
    show text "It's hard to imagine that the Earth's surface used to be basked in it. At least, that's what they tell us in the history books." with dissolve
    pause 3.0
    show text "I wonder what it feels like to feel the full strength of the sun on my face..." with dissolve
    pause 2.5
    show text "...to worry about the damage its rays could do..." with dissolve
    pause 2.5
    show text "...to feel its warmth on my back..." with dissolve
    pause 2.5
    show text "...to stand in its captivating glow." 
    pause 2.0


    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    #show eileen happy

    # These display lines of dialogue.

    y "I bet you wonder too."

    "Speck, the toad lily seems to wilt a little in hopelessness."
    "Like me, she has been sentenced to a life without sunlight, leaves always angled toward whatever sliver of light she can get that filters down to the lower middle ring."

    q "You talking to plants again, Sprout?"

    "I turn around to find my seemingly-always sleep deprived coworker, watching me with a lopsided grin."

    y "My name isn't Sprout, it's..."

    # player inpput yayyy
    $ playerName = renpy.input("What is your name?", length=20)

    # just a quick test line to make sure it's even stored
    # chat i barely know python omg

    "Ew, [playerName] is an ugly name..." 

    "Enzo places a hand on my head, ruffling my hair."
    e "I'll stop calling you Sprout when you start growing taller."

    y "Wild coming from someone who's barely taller than me."

    e "What'd you say?!"

    y "Never mind."

    "I shove his hand away."

    y "You know growing taller is impossible for me."

    "Enzo studies Speck, giving her a pitying look."

    e "That plant might not have much more time."

    y "Don't say that!" 

    e "It's the old woman's fault."
    e "Who opens a flower shop on the lower middle ring?"

    "I glance around as if there might be cameras, before lowering my voice an octave."

    y "Speaking of which, hasn't it been a while since she's come by?" 
    y "You'd think she'd want to check on her shop every now and then."

    # enzo would smirk here
    e "Maybe she's dead."

    # yay first game choices!!

    menu:

        "Don't say that!":
            jump dontSay

        "You think so?":
            jump thinkSo


label dontSay:
    y "Don't say that!"

    e "{i}*Laughs*{i} Sorry. I was only kidding."

    jump AllistarIntro

label thinkSo:
    y "Do you really think so?"

    e "What? No!"
    e "Damn, [playerName], I was only kidding."

    jump AllistarIntro

label AllistarIntro:
    "The door bell jingles, cutting our conversation short. Enzo and I make our way to the front as a familiar face inspects some of the wilting flowers by the shop entrance."

    y "Mr. Lewis, welcome back!"

    mr "Good Afternoon."

    "One of the flower shops few, if not only, regulars glances up, his scrutinizing gaze making me suddenly feel self-conscious."

    mr "You have a leaf in your hair."

    "I feel my cheeks flush as my hand goes to my hair."

    mr "The other side."

    e "{i}*Chuckles*{i}"

    "I wince as I swat the leaf away harder than intended, watching as it falls to the floor."
    "Mr. Lewis gathers a bundle of bleeding hearts, setting it on the counter."

    mr "This will be all for today."

    "He watches intently as I bundle the flowers up, clipping their stems before tying them together with twine."

    y "Would you like it wrapped?"

    mr "No thank you."

    "His fingers brush against mine as I hand him the flowers. I yank my hand back, surprised at how cold his skin is."
    "Mr. Lewis doesn't seem to notice my reaction."

    y "H-have a great day!"

    mr "You as well."

    "Mr. Lewis leaves the shop, once again leaving Enzo and me alone in the store."
    "We had grown accustomed to the mostly slow days, spending the hours making conversation and rearranging the plants."

    y "Should I go bother Enzo...?"

    # then i gotta figure out how to make "conversation mode..."

    jump EnzoConvo1

    label EnzoConvo1:
        $interactMode = True
        # reset the tapcount js in case we had an earlier convo
        $tapCount = 0;
        # my endless convo loop of doom
        while interactMode == True:
            # Show screen and wait for the player to click my boiiii
            call screen EnzoInteract1

            # or they don't have to #theirloss
            if _return == "leave":
                $ interactMode = False
                jump BloodMoonCont

            # if the player clicks him
            elif _return == "talk":
                # id show his convo sprite as usual
                # show  insertName at center with dissolve

                # then we have all the convo stuff depending on how many times we clicked him
                # need a default fallback one so we know we have no more interactions
                # maybe a surprise one hidden in too if ur for sm reasonn obessed with clicking him

                # Trigger different dialogue based on the click count
                if tapCount == 0:
                    y "Do you think he gets those flowers for a special woman?"

                    # where enzo would look disgusted
                    e "Hell no!"

                    y "Why not?"

                    e "Just a feeling."
                    e "Trust me on this one."

                    y "Okay...?"

                elif tapCount == 1:
                    y "You're looking tired again."

                    e "*Yawns* Is that so?"
                    e "It's fine. I had my daily dose of caffeine a couple of minutes ago."

                    y "You can't just replace your sleep with caffeine!"

                    e "Says who?"

                    y "You're impossible!"

                # if you tap him any more times this should just keep happening
                elif tapCount >= 2:
                    e "Yo, stop talking to me fool."

                # Increase tapCount so next time u touch him (ayo pause) a different dialogue appears
                $ tapCount += 1

                # Hide the  sprite before going back
                #hide  with dissolve







    label BloodMoonCont:
        "Let's continue the story shall we?"
        "Where were we?"

    # This ends the game.

    return
