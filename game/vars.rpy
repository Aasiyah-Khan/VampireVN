# This is the script with all vars and other stuff...
# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Enzo", image = "enzo")
define a = Character("Allistar")
define mr = Character("Mr. Lewis")
define y = Character("Me")
define q = Character("???")

$enzoBetrayal = 0
$allisterBetrayal = 0
$cameronBetrayal = 0
$maysonBetrayal = 0

$enzoLove = 0
$allisterLove = 0
$cameronLove = 0
$maysonLove = 0

# define some images
image EnzoTest = "EnzoTest.png"

image flowershopbg:
    "images/flowershopbg.png"
    yoffset 100

# to define images with emotions
image enzo:
 "images/enzo_default.png"
 zoom 0.30



# for how many times we tapped a dude
default tapCount = 0
# for interaction
default interactMode = False