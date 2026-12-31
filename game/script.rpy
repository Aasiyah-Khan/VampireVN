# The game starts here.
label start:


    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene black

    window hide

    # little chapter thingy

    show text "Act 1" with dissolve
    pause 2.0
    show text "Blood Moon" with dissolve
    pause 2.0
    hide text

    centered "Sunlight..."
    centered "It's hard to imagine that the Earth's surface used to be basked in it. At least, that's what they tell us in the history books." 
    centered "I wonder what it feels like to feel the full strength of the sun on my face..." with dissolve
    centered "...to worry about the damage its rays could do..." 
    centered "...to feel its warmth on my back..." with dissolve
    centered  "...to stand in its captivating glow." 
    window show

    scene flowershopbg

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
    show enzo

    y "My name isn't Sprout, it's..."

    # player inpput yayyy
    $ playerName = renpy.input("What is your name?", length=20)

    # just a quick test line to make sure it's even stored
    # chat i barely know python omg

    ##"Ew, [playerName] is an ugly name..." 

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
    hide enzo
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
            window hide
            # Show screen and wait for the player to click my boiiii
            call screen EnzoInteract1
          

            # or they don't have to #theirloss
            if _return == "leave":
                $ interactMode = False
                jump BloodMoonCont

            # if the player clicks him
            elif _return == "talk":
                window show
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
               
                
                elif tapCount == 2:
                    y "Any plans for after work today?"

                    e "Why? You wanna hang out with me?"

                    y "No thanks."
                    
                    e "C'mon, it'd be a good time."

                    y "Not after last time."
               

                # if you tap him any more times this should just keep happening
                elif tapCount >= 3:
                    e "Don't you have some plants to water?"
                    

                # Increase tapCount so next time u touch him (ayo pause) a different dialogue appears
                $ tapCount += 1
                # hide window

                # Hide the  sprite before going back
                #hide  with dissolve







label BloodMoonCont:
    scene black
    "The sun has already set by the time I finish my shift."
    "Cold air bites at my cheeks—summer has not yet arrived, not that the temperature down here changes much anyway."
    "Enzo left work early, complaining of a headache, leaving me to close alone."
    "It wasn't anything hard, just quiet."
    "There's something about working alone, with no customers that drives a person slowly insane."
    scene mooncitybg
    "I glance upward at the sky as I begin my descent to the lowest ring, navigating through the series of interconnected stairs, platforms, and elevated pathways."
    "High above, the moon peeks through the gaps in seemingly infinite infrastructure a full and an ominous red. "
    "{i}{color=#EE4B2B}A Blood Moon{/color}{/i}"
    "I shiver as I pass through the checkpoint separating the rings."
    "The guards pay me no mind; they're only there to ensure no lower ring filth tries to escape without permission."
    "Slightly underground, the air on the lowest ring always smells damp."
    "I hurry through crowded streets of filth and decay, trying to stick to the brighter areas."
    "Growing up on the lowest ring made me all too aware of the dangers that lurked in the shadows."
    "I stop in front of an alleyway, the only thing between me and home."
    "Despite taking this path every day, my nerves are on edge."

    menu:

        "Step Into the Alleyway":
            jump alleyStep

        "Turn Back":
            jump turnBack


label alleyStep:
    scene alleywaybg
    "Taking a deep breath to calm my nerves, I step into the alleyway."

    # this is where the sound would play...
    play sound "sounds/crashbodydrop.wav"

    "I'm no more than two feet into the darkness when a sound makes me freeze in my tracks."

   

    menu:

        "Who's there?":
            jump whoThere

        "Stay Silent":
            jump silence

label whoThere:
    y "Who's there?"

    "My voice sounds too loud in the silence following the crash."
    "All I hear is the sound of my breathing and beating heart, both rapid and unsteady."
    "I turn on the flashlight of my datapad, holding it in front of me like a weapon as I tiptoe through the alleyway."

    jump hisEyes

label silence:
    "The silence following the crash is almost as deafening as my heartbeat in my ears."
    "With shaking hands I turn on the flashlight of my datapad, wielding it in front of me like a sword."
    "The light does little to steady my nerves as I tiptoe forward, heart racing."

    jump hisEyes

label turnBack:
    "The only way to get to my apartment is through this alleyway. But maybe... maybe I can convince a neighbor to let me in through their way."
    "For some reason, the alleyway seems more dangerous than usual..."

    # play the sound
    play sound "sounds/crashbodydrop.wav"

    "As I turn around, a loud sound stops me in my tracks."

   

    y "{i}*Whispers*{/i} Someone getting jumped...?"
    y "{i}Something like that isn't unusual in these parts but...{/i}"
    y "{i}What if it is a break-in?{/i}"
    y "{i}What if it is my apartment?{/i}"
    y "Mocchi!"

    "The thought of my cat getting hurt throws me into a panic."
    "I whip back around toward the alleyway."

    # maybe have it so that you can click the alleyway but for now just jump...
    jump alleyway

label alleyway:
    scene alleywaybg
    "The alleyway is enshrouded in darkness and thick with silence."
    "With shaking hands, I turn on the flashlight on my datapad. The light does little to calm my nerves"
    "My pulse is almost deafening as I tiptoe forward."

    jump hisEyes

label hisEyes:
    "Something {color=#EE4B2B}glints red{/color} in the corner of my eye, causing me to freeze."
    "I swing the flashlight in that direction, holding back a scream."
    "A figure is crouched over a man, teeth buried in his neck. He snaps back, red eyes in a wild frenzy as he regards me with a mix of shock and fear."

    $ firstLetter = playerName[:1]
    e "[firstLetter]-[playerName]?!"

    "I can't stop staring at his teeth, or rather, his elongated fangs, dripping with blood."
    "He stands, a slightly deranged look in his eyes as he attempts to wipe at the blood on his face, only smearing it."

    menu:

        "Scream":
            jump scream

        "Run Away":
            jump runAway

label scream:
    y "Ah-"

    "A shadow whizzes toward me at inhuman speed, an icy hand clapping over my mouth."

    mr "Don't make a sound."

    y "{i}Mr. Lewis???{/i}"

    jump whatdoweDo

label runAway:
    "As I turn to run, a shadow blinks in front of me at an unnatural speed."   

    mr "Where do you think you're going?"

    y "{i}Mr. Lewis???{/i}"

    "I open my mouth to scream, but he claps an icy hand over it."

    mr "Let's not do that."

    jump whatdoweDo

label whatdoweDo:
    mr "What do you want me to do with her?"

    e "I...I don't know..."

    mr "She knows too much."

    e "This wasn't supposed to happen."

    mr "Well it's happened. We can't have her telling others."

    e "Yeah but she's..."

    mr "A coworker, nothing else."
    mr "You said that she's a lower ring dweller with no family, right?"
    mr "That makes things easier; no one will notice her gone."

    e "But the old lady-"

    mr "Will be the easiest to convince."

    "I blink back tears, watching as these two monsters discuss my life as if it's nothing more than the garbage that lined the streets of the lowest ring."
    "My breathing grows erratic as I realize I'm going to end up like the man on the ground."
    "Enzo studies me silently, his irises glow just as red as the blood moon."

    e "Let her speak."

    mr "But what if she screams?"

    e "She won't."

    "Mr. Lewis sighs as he steps away from me."

    mr "Very Well."

    "I clear my throat, dry with fear."

    menu:
        "What are you?":
            jump whtru
        
        "Is he dead?":
            jump isheded

label whtru:
    y "What are you?"

    mr "Isn't it obvious?"
    mt "We're vampires."
    
    "I laugh, cringing as it seems to reverberate through the alleyway."
    y "Vampires aren't real."

    mr "Do I look like the type to be making up fairytales?"

    y "No but..."

    mr "{i}*Sighs*{/i} Vampires are very real. not anything like the silly stories you humans spin."

    e "..."

    y "..."
    y "{i)Vampires can't be real...they just can't...but..."
    y "So you just jump people in alleyways and drink all their blood for a living?"
    y "Is that man even alive?"

    e "..."
    
    mr "Relax, he's fine."
    mr "He won't even remember what happened when he wakes up."

    e "This isn't what we do for a living. I swear."
    
    mr "There's no need to explain yourself to a human of all things."

    jump bloodlust

label isheded:
    y "Is he dead?"

    #Enzo looks confused for a second. 
    e "Who...? Oh... the man..."

    mr "He is obviously not dead."
    mr "He'll wake up soon. Won't even remember a thing."

    y "What'd you do to him?"

    e "..."

    mr "{i}*Sighs*{/i}"
    mr "We drank his blood."

    y "{i}*Scoffs*{/i} What? Are you vampires?"

    mr "Yes. Though your puny brain might find that hard to believe."


    y "This is ridiculous!"
    y "So you guys just what, jump random people in alleyways to take their blood for a living?"

    e "No!"
    e "This is... it's different tonight."

    jump bloodlust

label bloodlust:
    y "What do you mean?"

    mr "Be careful what you tell her."

    e "The blood moon... it increases our blood lust."

    y "Blood lust?"

    mr "{i}*Sighs*{/i} Our thirst for blood."

    e "On the night of the blood moon we're especially hungry for fresh blood... It's hard to control ourselves..."
    
    y "This is all too much to process."

    mr "I told you there's no point in involving a human in our affairs."

    e "But she's different, I can tell."
    e "She'll keep our secret."
    e "It's not like she knows many people anyway."

    y "{i}Wow, so that's how they see me.{/i}"
    y "{i}But if their assumptions are what will keep me alive, I don't intend on correcting them.{/i}"

    "It finally dawns on me..."

    y "Wait, so you guys know each other?"

    mr "Isn't it obvious?"

    menu:
        "Ask about:"

        "Their Friendship":
            y "So what? Are you guys like friends?"

            e "Yup."

            mr "Absolutely not!"
            mr "I would never willingly befriend this idiot."

            e "I'm actually his boss."
            e "As much as he hates to admit it."

            y "Boss of what?"

            e "Of—"

            mr "Perhaps for another time."
            mr "I'm sure our dear florist has heard enough secrets for the night."
            jump whyuhere

        "The Flowers":
            y "So those flowers {i}weren't{/i} for a special someone..."

            mr "What?!"

            y "Nevermind!"
            jump whyuhere

label whyuhere:
    mr "I've actually been wondering, Miss Florist."
    mr "Why exactly are you in this alleyway?"

    "I freeze at his question."
    "It would probably be best to be honest in a situation like this. "
    "I don't know what sort of powers the vampires are hiding from me."

    y "Well, I..."

    menu:
        "Live Here":
            y "I live at the end of this alleyway."
            y "The entrance to my apartment is here."

            jump whyhere


        "Heard a Sound":
            y "I heard a crashing sound..."

            e "Oops!"

            mr "Way to be subtle."
            mr "But tell me this..."
            mr "Why would you knowingly walk towards a loud suspicious sound?"
            mr "Surely you can't be that stupid to put your life on the line out of mere curiosity."

            y "{i}Damn, he really does see through everything.{/i}"
            y "I live here; at the end of this alleyway is the entrance to my apartment"
            y "I was scared that there was a break-in."

            jump whyhere

label whyhere:
    mr "Here?"
    mr "Surely that isn't safe."

    y "{i}How strange that he suddenly cares about my safety.{/i}"
    y "It's how I've always lived."
    y "Usually nothing happens down here."
    
    "I give a pointed look at the body behind them."

    e "So we just happened to choose the wrong alleyway by chance?"

    y "Crazy right?"

    e "I call it fate."
    e "Maybe we're meant to be."

    mr "Ignore him."
    mr  "He's obviously not right in the head due to the blood moon."
    mr "You should go home now."



            




















    # This ends the game.

    return
