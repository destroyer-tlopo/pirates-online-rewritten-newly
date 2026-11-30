"""
What's up TLOPO gamers, my name's Destroyer and you are currently looking at the Pirates Online
Rewritten Landwalker code that was publicly released back in the day! I have made a good amount of changes to it
to suit the needs that I wanted out of it, but I also made sure to keep it as close to the original
as possible.

I also took the liberty to make comments on basically the entire codebase!!!!

Now this might seem like a monmentuous task, but since most of this code is copy-paste, it really wasn't.

Also, by codebase, I mean just this file, because that IS the entire codebase (besides imports ofc).

Feel free to take a peek at all the code and modify it in any way you want. Just know that this is
originally made by all of the developers of Pirates Online Rewritten with some tweaks here and there
by myself.

Enjoy!

P.S. I made it so that all of my comments look like this comment here. This means that any comments
made originally by the Rewritten devs use the "#" before them. I also spaced out all of my comments
so they're more readable in VSCode (since for me, these comments use the same color as some of the code
it's next to).
"""

import direct.directbase.DirectStart
from direct.gui.OnscreenText import OnscreenText
from direct.gui.DirectGui import *
from panda3d.core import *
from pandac.PandaModules import CardMaker
from pandac.PandaModules import NodePath
from direct.directnotify import DirectNotifyGlobal
from direct.distributed import DistributedObject
import BodyDefs

"""These imports used to be a bit later in the code, but I moved them here because why wouldn't I 
do that."""

from direct.task import Task
from direct.actor.Actor import Actor
from direct.showbase import DirectObject
from direct.gui.DirectGui import *
from pandac.PandaModules import *
from direct.interval.IntervalGlobal import *
from direct.showbase.InputStateGlobal import inputState
from direct.controls.GravityWalker import GravityWalker

from panda3d.core import *

"""I absolutely love that there's not one, not two, but THREE different imports for panda3d.core...
There's also a few more duplicate imports too.
Am I going to do anything about it? No lmao"""

import direct.directbase.DirectStart
from direct.gui.OnscreenText import OnscreenText
from direct.gui.DirectGui import *
from panda3d.core import *

"""I was about to make fun of them importing random but it IS ACTUALLY used once in the code.
Refer to tortugaTeleport() for more info."""

import random


"""I literally have NO clue why they have DistributedObject here. For context, DistributedObjects are
objects that load in separate from the base models in the game. Think of like searachable crates for
an example. They have characteristics different from just a model so they're labeled as a DistributedObject
instead.

My guess for why this is here is that they wanted to add those models into this landwalker."""

class ObjectServer(DistributedObject.DistributedObject):
    notify = DirectNotifyGlobal.directNotify.newCategory('ObjectServer')
    
    def __init__(Cat, cr):
        DistributedObject.DistributedObject.__init__(Cat, cr)

"""This is code that is meant for putting a loading screen. Specifically it is for Tortuga's loading
screen. Why is it here? Well because it's the first thing you see, so why wouldn't it be the first
(working) code snippet!"""

loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_tortuga.jpg', pos = (0, 20, .3), parent=render2d)
loadingImage1.setScale(.7)
loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
loadingImage.reparentTo(aspect2d)      
loadingImage.setPos(0, 0, 0.0)
loadingImage.setScale(.21)
base.graphicsEngine.renderFrame()
base.graphicsEngine.renderFrame()




#Print that version info!
print("This version is as of November 15th, 2023 at 4:23AM.")

#Load That Sky!

"""I agree sky developer. This code is just loading the skydome and then changing it using the task
manager."""

sky = loader.loadModel("phase_2/models/sky/PiratesSkyDome.bam")
sky.reparentTo(render)
# cloudcover = loader.loadModel("cloudOverlay.bam")
# cloudcover.ls()
# cloudcover.reparentTo(sky)
LightClouds = loader.loadTexture("phase_2/maps/clouds_light.jpg")
MediumClouds = loader.loadTexture("phase_2/maps/clouds_medium.jpg")
Stars = loader.loadTexture("phase_2/maps/stars.jpg")

sky.findAllMatches("**/CloudsTop").show()
sky.findAllMatches("**/Top").hide()
sky.findAllMatches("**/Horizon").show()
sky.findAllMatches("**/Sides").show()

def BeginOfSkyChange(task):
    def SkyChangeStart(task):
        print("Starting sky change...")
        print("Sky Change Initialized.")
        def SkyChange1(task):
            print("Loading Sky Change 1...")
            sky.setColor(0.25,0.5,1.5,1)
            sky.setTexture(MediumClouds,1)
            print("Sky Change 1 Initialized.")
            print("Waiting for completion...")
            def SkyChange2(task):
                print("Sky Change 1 Completed.")
                print("Loading Sky Change 2...")
                sky.setColor(0.25,0,.75,1)
                sky.setTexture(MediumClouds,1)
                print("Sky Change 2 Initialized.")
                print("Waiting for completion...")
                def SkyChange3(task):
                    print("Sky Change 2 Completed.")
                    print("Loading Sky Change 3...")
                    sky.setColor(0,0,0)
                    sky.setTexture(Stars,1)
                    print("Sky Change 3 Initialized.")
                    def SkyLoopStart(task):
                        print("Sky Change 3 Completed")
                        print("Sky Change 4 Loading...")
                        sky.setColor(0.70,0.25,0.05,0.5)
                        sky.setTexture(LightClouds,1)
                        print("Sky Change 4 Initialized")
                        return task.done
                    myTask = taskMgr.doMethodLater(30, SkyLoopStart, 'tickTask')
                    return task.done
                myTask = taskMgr.doMethodLater(30, SkyChange3, 'tickTask')
                return task.done
            myTask = taskMgr.doMethodLater(30, SkyChange2, 'tickTask')
            return task.done
        myTask = taskMgr.doMethodLater(0.0000000000000001, SkyChange1, 'tickTask')
        return task.done
    myTask = taskMgr.doMethodLater(0.000000000000000001, SkyChangeStart, 'tickTask')
    return task.done
myTask = taskMgr.doMethodLater(0.000000000000000001, BeginOfSkyChange, 'tickTask')


####################################################################

"""we could have had moon code smh"""

#moon = loader.loadModel("stars.bam")
#moon.reparentTo(sky)

#moon.place()

####################################################################

"""You know that cool rope that's used for the GUI in pirates? It's being initialized here. It's used
for all of the buttons you'll see in the game to "connect" them together."""

select = loader.loadModel("phase_2/models/gui/avatar_chooser_rope.bam")

"""Love it when caverns are both on and off at the same time. Schrodinger's caves.
As for SmashoOn, that's referring to Cave of Lost Souls.
Why is it being called specifically here? Don't ask me LMAO"""

cavernson = False
cavernsoff = False
SmashoOn = False


"""This is where the character is rendered. This code basically goes through the process of giving the
player their associated animations and hiding all of the clothing layers associated with the character.

Right now, it loads in the male pirate character and the rest of the code is based off that assumption.
If you want to load in a female pirate, this code will have to be rewritten to work with the female pirate due 
to the differences in the models.

This process can be made more efficient using stash / unstash instead of show / hide, but I kept it as it
was written in this Pirates Online Rewritten version instead. :P"""


Cat = Actor("phase_2/models/char/mp_2000.bam",
                                            {"running-jump-idle":"phase_2/models/char/mp_jump.bam",
                                            "walk":"phase_2/models/char/mp_walk.bam",
                                            "turnLeft1":"phase_2/models/char/mp_spin_left.bam",
                                            "turnRight2":"phase_2/models/char/mp_spin_right.bam",
                                            "neutral":"phase_2/models/char/mp_idle_centered.bam",
                                            "run":"phase_2/models/char/mp_run.bam"})

Cat.reparentTo(render)
Cat.findAllMatches("**/clothing_layer1*").hide() 
Cat.findAllMatches("**/clothing_layer2*").hide() 
Cat.findAllMatches("**/clothing_layer3*").hide() 
Cat.findAllMatches("**/hair*").hide()
Cat.findAllMatches("**/acc*").hide() 
Cat.findAllMatches("**/beard*").hide() 
Cat.findAllMatches("**/mustache*").hide() 
Cat.findAllMatches("**/gh_master_face*").hide()
Cat.findAllMatches("**/body_armpit*").hide()
Cat.findAllMatches("**/body_forearm*").hide()
Cat.findAllMatches("**/body_foot*").hide()
Cat.findAllMatches("**/body_shoulder*").hide()
Cat.findAllMatches("**/body_torso*").hide()
Cat.findAllMatches("**/body_waist*").hide()
Cat.findAllMatches("**/body_knee*").hide()
Cat.findAllMatches('**/body_belt').hide()
Cat.findAllMatches('**/body_collar_sharp').hide()
Cat.findAllMatches('**/body_collar_round').hide()

"""Pretty much all of this code is just working off of the male pirate model to make it look like
my Destroyer pirate. If you want to change this, you will have to go through the pirate's model
hierarchy to find what layer components to show or hide and load in the desired model components.
You can find all of the relevant layers by using the ls() command (such as Cat.ls() in this case).
Although that will not list every single body part. That would require a different ls command which I forgot what it was because I deleted it X_X)"""

"""In the comments for this part, I call it 'rendering' and the game loads them in. That is sorta true but sorta not.
The game has already rendered the base pirate character but we are just showing and hiding specific parts so that the pirate looks like how we
want it to. With show/hide commands, you are not changing the load state of the items, as that is what the stash/unstash command does."""

"""Admiral Hat"""

Cat.findAllMatches('**/clothing_layer1_hat_admiral').show()

"""This code is the stuff that loaded in JDP's pirate. I kept it commented so you could easily change it back."""

#Cat.findAllMatches('**/clothing_layer1_hat_barbossa_feather').show()
#Cat.findAllMatches('**/clothing_layer2_vest_closed_base').show()

"""Closed vest for Night Vest rendering. For a long vest, you will need to add the vest_closed_long component (I think)."""

Cat.findAllMatches('**/clothing_layer2_vest_closed_front').show()

"""Long Coat rendering. Changing the coat for a different long coat is just a texture swap. Short Jackets IDK lol."""

Cat.findAllMatches('**/clothing_layer3_coat_long_torso').show()
Cat.findAllMatches('**/clothing_layer3_coat_long_legs').show()

"""Loads in the untucked version of the pant model. Changing this to the other version is just "tucking it"."""

pantModel = Cat.findAllMatches('**/clothing_layer1_pant_untucked_base').show()

"""Belt rendering. There's square buckles and oval buckles."""

Cat.findAllMatches('**/clothing_layer2_belt_oval').show()
Cat.findAllMatches('**/clothing_layer2_belt_buckle_oval').show()

"""Boot rendering. This loads in the short version of the boots. There's also long boots and boot cuffs."""

Cat.findAllMatches('**/clothing_layer1_shoe_boot_short_left').show()
Cat.findAllMatches('**/clothing_layer1_shoe_boot_short_right').show()

"""Shirt collar rendering. This is a pain because of how many different shirt collar models there are. Good luck if you want to mess with this.
I will say though that there's 'square', 'v_low', 'v_high1', 'v_high2', and 'v_high3'"""

Cat.findAllMatches('**/clothing_layer1_shirt_common_collar_v_high2').show()

"""Beard rendering. The comments below this show the different beard types I went through while finding
the one I wanted so hopefully the list will help you.
It also sets the color of the beard to the color I got from eyedropping the hair color I got from
the change-a-pirate screen in Photoshop. I assume you can just do the same with all the colors in the game, or whatever color you like lol."""

"""beardg0, f1, f0, a1, a0, c1, c3, c2, """

"""h0, i0"""

beard = Cat.findAllMatches("**/beard_h0")
beard.show()

"""Notice that when setting the color, it is out of '1' instead of out of '255'. You can use fractions
# out of 255 to account for this."""

beard.setColor(200/255.0, 153/255.0, 73/255.0, 255/255.0)


"""Hair rendering. Same process as with the beard render however there was the added component of
finding out about the 'hair_base' model. It looks incredibly weird without that model loaded lol."""

"""h0, i0, a1_cut_badanna, a0_cut_bandanna"""

"""a0, a1, b1, e1,f0, g0"""

mullet = Cat.findAllMatches("**/hair_h0")
hairBase = Cat.findAllMatches("**/hair_base")
mullet.show()
hairBase.show()
mullet.setColor(200/255.0, 153/255.0, 73/255.0, 255/255.0)
hairBase.setColor(200/255.0, 153/255.0, 73/255.0, 255/255.0)

"""Eyebrow rendering. Same process. You get the point by now."""

eyebrowLeft = Cat.findAllMatches("**/hair_eyebrow_left")
eyebrowRight = Cat.findAllMatches("**/hair_eyebrow_right")
eyebrowLeft.show()
eyebrowRight.show()
eyebrowLeft.setColor(200/255.0, 153/255.0, 73/255.0, 255/255.0)
eyebrowRight.setColor(200/255.0, 153/255.0, 73/255.0, 255/255.0)

"""This code snippet is interesting. This is basically iterating through every node within the pirate's
body hierarchy and coloring them. This allows for skin color to be a thing. Same RGB out of 1 tomfoolery
as with the hair color (this is just true in panda in general)."""

for node in Cat.findAllMatches("**/body*"):
    node.setColor(255/255.0, 229.5/255.0, 181.05/255.0, 1)

"""This code snippet actually uses BodyDefs.py (which wasn't previously in this landwalker) to
plug into the rendering of the character to allow for the game's different body types.
This is set to use the old muscular body type (known by all epic tlopo gamers as the dorito)"""

"""The index of the body you are using from BodyDefs.py MaleBodies"""

BODY_TYPE_INDEX = 4

for jointName, jointDict in BodyDefs.MaleBodyShapeControlJointMatrix.items():
  joint = Cat.controlJoint(None, 'modelRoot', jointName)
  vector = jointDict[BODY_TYPE_INDEX]
  if jointName.find('def') != -1:
    joint.setScale(vector)
  else:
    joint.setPos(vector)

Cat.findAllMatches('**/').show()

"""Awesome! So that was all of the process to get the model render ready, but now we need to load
of the textures. All of that is done here. It's pretty simple. It's just taking the texture file
from the phase files directly and just puts it onto the model. Since the game doesn't care what
texture is put on what model, you can come up with some very funny shenanigans."""

"""Anyways, these are the textures I needed to make Destroyer look "Destroyery". Switch them up as you
wish!!!"""

hat = loader.loadTexture('phase_2/maps/PM_hat_admiral.jpg')
Cat.find('**/clothing_layer1_hat_admiral').setTexture(hat, 1)

coat = loader.loadTexture('phase_2/maps/PM_coat_long_cloth_lighttrim.jpg')
Cat.find('**/clothing_layer3_coat_long_torso').setTexture(coat, 1)
Cat.find('**/clothing_layer3_coat_long_legs').setTexture(coat, 1)

"""Normally these pants are just white so the game would just color them using its own code (COLOR WHEEL GLITCH HEH)
but we don't have that code and I don't really care to make that work. So literally what I did to get
the iconic destroyer pants was literally just recolor the pants texture in photoshop and chuck it into
the phase files. You could literally do this with any texture if you wanted. Go wild."""

pants = loader.loadTexture('phase_2/maps/PM_pant_long_pants_untucked_plain4.jpg')
Cat.find('**/clothing_layer1_pant_untucked_base').setTexture(pants, 1)

vest = loader.loadTexture('phase_2/maps/PM_vest_closed_stripe.jpg')
Cat.find('**/clothing_layer2_vest_closed_front').setTexture(vest, 1)

bootsText = loader.loadTexture('phase_2/maps/PM_shoe_medium_boots_laced.jpg')
Cat.find('**/clothing_layer1_shoe_boot_short_left').setTexture(bootsText, 1)
Cat.find('**/clothing_layer1_shoe_boot_short_right').setTexture(bootsText, 1)

beltStrap = loader.loadTexture('phase_2/maps/PM_belt_strap_oval.jpg')
Cat.find('**/clothing_layer2_belt_oval').setTexture(beltStrap, 1)

beltBuckle = loader.loadTexture('phase_2/maps/PM_belt_buckle_oval.jpg')
Cat.find('**/clothing_layer2_belt_buckle_oval').setTexture(beltBuckle, 1)

shirt = loader.loadTexture('phase_2/maps/PM_shirt_shared_cloth_plain2.jpg')
Cat.find('**/clothing_layer1_shirt_common_collar_v_high2').setTexture(shirt, 1)

faceTat = loader.loadTexture("phase_2/maps/tattoo_skull_face.jpg")
faceNode = Cat.find('**/body_master_face*')
faceNp = NodePath('face')
ts = TextureStage('ts')
ts.setMode(TextureStage.MBlend)
faceNp.setTexture(ts, faceTat)
faceNp.setTexOffset(ts, 1, 0)
faceNp.setTexScale(ts, 0.5, 0.5)
faceNp.reparentTo(faceNode)


"""From this point, it is almost entirely code from Pirates Online Rewritten. It is not for the faint
of heart for there are lots of scary things down there."""

"""For this code, it is just creating those weird enemies on Kingshead."""

Veteran1 = Actor("phase_2/models/char/mp_2000.bam",
                                            {"drill":"phase_4/models/char/mp_bayonet_drill.bam",
                                            "walk":"phase_4/models/char/mp_bayonet_attack_walk.bam"})
Veteran2 = Actor("phase_2/models/char/mp_2000.bam",
                                            {"drill":"phase_4/models/char/mp_bayonet_drill.bam",
                                            "walk":"phase_4/models/char/mp_bayonet_attack_walk.bam"})
Veteran3 = Actor("phase_2/models/char/mp_2000.bam",
                                            {"drill":"phase_4/models/char/mp_bayonet_drill.bam",
                                            "walk":"phase_4/models/char/mp_bayonet_attack_walk.bam"})
Veteran4 = Actor("phase_2/models/char/mp_2000.bam",
                                            {"drill":"phase_4/models/char/mp_bayonet_drill.bam",
                                            "walk":"phase_4/models/char/mp_bayonet_attack_walk.bam"})
Veteran5 = Actor("phase_2/models/char/mp_2000.bam",
                                            {"drill":"phase_4/models/char/mp_bayonet_drill.bam",
                                            "walk":"phase_4/models/char/mp_bayonet_attack_walk.bam"})
Veteran6 = Actor("phase_2/models/char/mp_2000.bam",
                                            {"drill":"phase_4/models/char/mp_bayonet_drill.bam",
                                            "walk":"phase_4/models/char/mp_bayonet_attack_walk.bam"})
Veteran = [Veteran1, Veteran2, Veteran3, Veteran4, Veteran5, Veteran6]

Guard1 = Actor("phase_2/models/char/mp_2000.bam")
Guard2 = Actor("phase_2/models/char/mp_2000.bam")
Guards = [Guard1, Guard2]

Remington = Actor("phase_2/models/char/mp_2000.bam")


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def tortugaTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_tortuga.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,-817.23,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.reparentTo(render)
    TortugaOcean.reparentTo(render)
    TortugaBuildings.reparentTo(render)
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #Smasho Cave
    SmashoCave.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################

    """Out of every island, Tortuga is the only one with random spawn positions. I wonder if these guys like Tortuga?"""

    spawnpos = random.randint(1,2)
    if spawnpos == 1:
        Cat.setY(-597.64)
        Cat.setX(23.68)
        Cat.setZ(4.21)
        Cat.setH(368.84)
    elif spawnpos == 2:
        Cat.setY(-152.03)
        Cat.setX(325.4)
        Cat.setZ(1.6)
        Cat.setH(442.16)
    for i in range(len(audio)):
        audio[i].stop()
    audio[1].setLoop(True)
    audio[1].play() 
    audio[1].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()

"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

tortugabutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                     select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=tortugaTeleport)
tortugabutton.setPos(1.54,0,-0.25)  

textPlayer1 = TextNode('node name')
textPlayer1.setText("Tortuga")
textNodePathPlayer1 = aspect2d.attachNewNode(textPlayer1)
textNodePathPlayer1.setScale(.16)
textNodePathPlayer1.reparentTo(tortugabutton)
textPlayer1.setTextColor(1,1,1,1)
textNodePathPlayer1.setPos(-0.28,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def devilsTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_anvil.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = True
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.reparentTo(render)
    DevilsBuildings.reparentTo(render)
    DevilsOcean.reparentTo(render)
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #Smasho Cave
    SmashoCave.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(-521.49)
    Cat.setX(-5.04)
    Cat.setZ(3.93)
    Cat.setH(343.1)
    for i in range(len(audio)):
        audio[i].stop()
    audio[0].setLoop(True)
    audio[0].play()
    audio[0].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

devilsbutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                               select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=devilsTeleport)
devilsbutton.setPos(1.54,0,0)

textPlayer2 = TextNode('node name')
textPlayer2.setText("Devil's Anvil")
textNodePathPlayer2 = aspect2d.attachNewNode(textPlayer2)
textNodePathPlayer2.setScale(.16)
textNodePathPlayer2.reparentTo(devilsbutton)
textPlayer2.setTextColor(1,1,1,1)
textNodePathPlayer2.setPos(-0.40,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def cubaTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_cuba.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.reparentTo(render)
    CubaBuildings.reparentTo(render)
    CubaOcean.reparentTo(render)
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #Smasho Cave
    SmashoCave.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(-772.75)
    Cat.setX(-128.39)
    Cat.setZ(2.04)
    Cat.setH(426.83)
    for i in range(len(audio)):
        audio[i].stop()
    audio[3].setLoop(True)
    audio[3].play()
    audio[3].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

cubabutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                  select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=cubaTeleport)
cubabutton.setPos(1.54,0,-0.125)


textPlayer3 = TextNode('node name')
textPlayer3.setText("Cuba")
textNodePathPlayer3 = aspect2d.attachNewNode(textPlayer3)
textNodePathPlayer3.setScale(.16)
textNodePathPlayer3.reparentTo(cubabutton)
textPlayer3.setTextColor(1,1,1,1)
textNodePathPlayer3.setPos(-0.20,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def delFuegoTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_del_fuego.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = True
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = True
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.reparentTo(render)
    delFuegoBuildings.reparentTo(render)
    delFuegoOcean.reparentTo(render)
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #Smasho Cave
    SmashoCave.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(288.05)
    Cat.setX(-1369.14)
    Cat.setZ(8.69)
    Cat.setH(-674.71)
    for i in range(len(audio)):
        audio[i].stop()
    audio[4].setLoop(True)
    audio[4].play()
    audio[4].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment."""

delFuegobutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                      select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=delFuegoTeleport)
delFuegobutton.setPos(1.54,0,-0.375)


textPlayer5 = TextNode('node name')
textPlayer5.setText("Padres Del Fuego")
textNodePathPlayer5 = aspect2d.attachNewNode(textPlayer5)
textNodePathPlayer5.setScale(.16)
textNodePathPlayer5.reparentTo(delFuegobutton)
textPlayer5.setTextColor(1,1,1,1)
textNodePathPlayer5.setPos(-0.5,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def cangrejosTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_cangrejos.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.reparentTo(render)
    CangrejosBuildings.reparentTo(render)
    CangrejosOcean.reparentTo(render)
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #Smasho Cave
    SmashoCave.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(-147.48)
    Cat.setX(-17.43)
    Cat.setZ(2.75)
    Cat.setH(-31.22)
    for i in range(len(audio)):
        audio[i].stop()
    audio[2].setLoop(True)
    audio[2].play()
    audio[2].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

cangrejosbutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=cangrejosTeleport)
cangrejosbutton.setPos(1.54,0,-0.5)

textPlayer4 = TextNode('node name')
textPlayer4.setText("Isla Cangrejos")
textNodePathPlayer4 = aspect2d.attachNewNode(textPlayer4)
textNodePathPlayer4.setScale(.16)
textNodePathPlayer4.reparentTo(cangrejosbutton)
textPlayer4.setTextColor(1,1,1,1)
textNodePathPlayer4.setPos(-0.41,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def driftwoodTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_driftwood.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.reparentTo(render)
    DriftwoodBuildings.reparentTo(render)
    DriftwoodOcean.reparentTo(render)
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #Smasho Cave
    SmashoCave.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(-125.1)
    Cat.setX(-114.20)
    Cat.setZ(1.43)
    Cat.setH(-343.39)
    for i in range(len(audio)):
        audio[i].stop()
    audio[5].setLoop(True)
    audio[5].play()
    audio[5].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

driftwoodbutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=driftwoodTeleport)
driftwoodbutton.setPos(1.54,0,-0.625)


textPlayer6 = TextNode('node name')
textPlayer6.setText("Driftwood Island")
textNodePathPlayer6 = aspect2d.attachNewNode(textPlayer6)
textNodePathPlayer6.setScale(.16)
textNodePathPlayer6.reparentTo(driftwoodbutton)
textPlayer4.setTextColor(1,1,1,1)
textNodePathPlayer6.setPos(-0.5,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""


"""WAIT WAIT WAIT, before you go through the rest of this code to see how copy-paste it is, just know that kingshead is different.
This is because the kingsheadTeleport function does all of that character modification for those enemies within this function. I go over more detail on that in that
section of the code.

Okay, continue scrolling."""

def kingsheadTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_kingshead.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.reparentTo(render)
    KingsheadBuildings.reparentTo(render)
    KingsheadOcean.reparentTo(render)
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #Smasho Cave
    SmashoCave.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(437.59)
    Cat.setX(-943.02)
    Cat.setZ(21.06)
    Cat.setH(-799.58)
    for i in range(len(audio)):
        audio[i].stop()
    audio[6].setLoop(True)
    audio[6].play()
    audio[6].setVolume(0.25)
    
    """If you were reading my comments, this is the code section I was referring to that was different.
    For this part, it is just doing the character rendering for the veterans here. I won't go over
    the details of how the character rendering is done since I did that at the beginning, but just
    know that it is basically the same for these characters but uses the navy clothes here instead.
    Also, sepcifically for this, it has the navy animations and the bayonet."""

    for i in range(0,6):
        Veteran[i].reparentTo(render)
        Veteran[i].findAllMatches("**/clothing_layer1*").hide() 
        Veteran[i].findAllMatches("**/clothing_layer2*").hide() 
        Veteran[i].findAllMatches("**/clothing_layer3*").hide() 
        Veteran[i].findAllMatches("**/hair*").hide()
        Veteran[i].findAllMatches("**/acc*").hide() 
        Veteran[i].findAllMatches("**/beard*").hide() 
        Veteran[i].findAllMatches("**/mustache*").hide() 
        Veteran[i].findAllMatches("**/gh_master_face*").hide()
        Veteran[i].findAllMatches("**/body_armpit*").hide()
        Veteran[i].findAllMatches("**/body_forearm*").hide()
        Veteran[i].findAllMatches("**/body_foot*").hide()
        Veteran[i].findAllMatches("**/body_shoulder*").hide()
        Veteran[i].findAllMatches("**/body_torso*").hide()
        Veteran[i].findAllMatches("**/body_waist*").hide()
        Veteran[i].findAllMatches("**/body_knee*").hide()
        Veteran[i].findAllMatches("**/body_belt*").hide()
        Veteran[i].findAllMatches("**/clothing_layer3_coat_navy*").show()
        Veteran[i].findAllMatches("**/clothing_layer1_pant_navy*").show()
        Veteran[i].findAllMatches("**/clothing_layer1_shoe_navy*").show()
        Veteran[i].findAllMatches("**/clothing_layer1_shoe__india_navy*").show()
        Veteran[i].findAllMatches("**/clothing_layer1_hat_navy*").show()
        Veteran[i].loop("drill")
        rightHand = Veteran[i].exposeJoint(None, 'modelRoot', 'weapon_right')
        bayonet = Actor("phase_3/models/handheld/musket_bayonet.bam")
        bayonet.reparentTo(rightHand)
        vet = TextNode('node name')
        vet.setText("Veteran Lv 18")
        textNodePath = aspect2d.attachNewNode(vet)
        textNodePath.setScale(.5)
        textNodePath.reparentTo(Veteran[i])
        textNodePath.setPos(Veteran[i].getX(), Veteran[i].getY(), 7.1)


        textNodePath.setBillboardAxis()
        textNodePath.setBillboardPointWorld()
        textNodePath.setBillboardPointEye()

    """Same stuff like the veteran render code, just for the sergeants at the front of the island.
    Nothing too special going on here."""

    for i in range(0,2):
        Guards[i].reparentTo(render)
        Guards[i].findAllMatches("**/clothing_layer1*").hide() 
        Guards[i].findAllMatches("**/clothing_layer2*").hide() 
        Guards[i].findAllMatches("**/clothing_layer3*").hide() 
        Guards[i].findAllMatches("**/hair*").hide()
        Guards[i].findAllMatches("**/acc*").hide() 
        Guards[i].findAllMatches("**/beard*").hide() 
        Guards[i].findAllMatches("**/mustache*").hide() 
        Guards[i].findAllMatches("**/gh_master_face*").hide()
        Guards[i].findAllMatches("**/body_armpit*").hide()
        Guards[i].findAllMatches("**/body_forearm*").hide()
        Guards[i].findAllMatches("**/body_foot*").hide()
        Guards[i].findAllMatches("**/body_shoulder*").hide()
        Guards[i].findAllMatches("**/body_torso*").hide()
        Guards[i].findAllMatches("**/body_waist*").hide()
        Guards[i].findAllMatches("**/body_knee*").hide()
        Guards[i].findAllMatches("**/body_belt*").hide()
        Guards[i].findAllMatches("**/clothing_layer3_coat_navy*").show()
        Guards[i].findAllMatches("**/clothing_layer1_pant_navy*").show()
        Guards[i].findAllMatches("**/clothing_layer1_shoe_navy*").show()
        Guards[i].findAllMatches("**/clothing_layer1_shoe__india_navy*").show()
        Guards[i].findAllMatches("**/clothing_layer1_hat_navy*").show()
        gua = TextNode('node name')
        gua.setText("Sergeant Lv 12")
        textNodePath = aspect2d.attachNewNode(gua)
        textNodePath.setScale(.5)
        textNodePath.reparentTo(Guards[i])
        textNodePath.setPos(Guards[i].getX(), Guards[i].getY(), 7.1)

        textNodePath.setBillboardAxis()
        textNodePath.setBillboardPointWorld()
        textNodePath.setBillboardPointEye()


        CatrightHand = Guards[i].exposeJoint(None, 'modelRoot', 'weapon_right')

        """EXCEPT FOR THIS!!!!!!!!!
        For some reason, they decided to give those sergeants the tspine model. I have no clue
        why they did that, but here it is!"""

        Sword = Actor("phase_3/models/handheld/pir_m_hnd_swd_davyJones_j.bam")
        Sword.reparentTo(CatrightHand)
        Sword.setHpr(Guards[i].getHpr())

    """Here's the Remington character render code. Something funny here is that they dont bother rendering
    the hair_base that I did for my Destroyer pirate, so he looks very funny as a result. Check it out in the game
    by going where Remington the Vicious would spawn in the normal Pirates Online."""

    Remington.reparentTo(render)
    Remington.findAllMatches("**/clothing_layer1*").hide()  
    Remington.findAllMatches("**/clothing_layer2*").hide() 
    Remington.findAllMatches("**/clothing_layer3*").hide() 
    Remington.findAllMatches("**/hair*").hide()
    Remington.findAllMatches("**/acc*").hide() 
    Remington.findAllMatches("**/beard*").hide() 
    Remington.findAllMatches("**/mustache*").hide() 
    Remington.findAllMatches("**/gh_master_face*").hide()
    Remington.findAllMatches("**/body_armpit*").hide()
    Remington.findAllMatches("**/body_forearm*").hide()
    Remington.findAllMatches("**/body_foot*").hide()
    Remington.findAllMatches("**/body_shoulder*").hide()
    Remington.findAllMatches("**/body_torso*").hide()
    Remington.findAllMatches("**/body_waist*").hide()
    Remington.findAllMatches("**/body_knee*").hide()
    Remington.findAllMatches("**/body_belt*").hide()
    Remington.findAllMatches("**/clothing_layer3_coat_eitc*").show()
    Remington.findAllMatches("**/clothing_layer1_pant_eitc*").show()
    Remington.find("**/hair_a1").show()

    """This is the code that is positioning all of the enemies on Kingshead. Nothing really special,
    except for the fact that they setY first instead of setX first, which is an unusual convention.
    I'm pretty sure it doesnt matter what order you do it in."""

    Remington.setY(-694.25)
    Remington.setX(209.96)
    Remington.setZ(222.9)
    Remington.setH(881.13)

    Veteran1.setY(656.31)
    Veteran1.setX(-281.65)
    Veteran1.setZ(67.98)
    Veteran1.setH(630.4)

    Veteran2.setY(656.31)
    Veteran2.setX(-291.65)
    Veteran2.setZ(67.98)
    Veteran2.setH(630.4)

    Veteran3.setY(646.31)
    Veteran3.setX(-281.65)
    Veteran3.setZ(67.98)
    Veteran3.setH(630.4)

    Veteran4.setY(646.31)
    Veteran4.setX(-291.65)
    Veteran4.setZ(67.98)
    Veteran4.setH(630.4)

    Veteran5.setY(636.31)
    Veteran5.setX(-281.65)
    Veteran5.setZ(67.98)
    Veteran5.setH(630.4)

    Veteran6.setY(636.31)
    Veteran6.setX(-291.65)
    Veteran6.setZ(67.98)
    Veteran6.setH(630.4)

    Guard1.setY(504)
    Guard1.setX(-536.92)
    Guard1.setZ(59.71)
    Guard1.setH(-1345.72)

    Guard2.setY(531.25)
    Guard2.setX(-536.92)
    Guard2.setZ(59.71)
    Guard2.setH(-1345.72)

    """Now we're back to our regularly scheduled program (literally)."""

    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

kingsheadbutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=kingsheadTeleport)
kingsheadbutton.setPos(1.54,0,-0.75)


textPlayer7 = TextNode('node name')
textPlayer7.setText("Kingshead")
textNodePathPlayer7 = aspect2d.attachNewNode(textPlayer7)
textNodePathPlayer7.setScale(.16)
textNodePathPlayer7.reparentTo(kingsheadbutton)
textPlayer4.setTextColor(1,1,1,1)
textNodePathPlayer7.setPos(-0.35,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def pvpSpanishTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_avaricia.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.reparentTo(render)
    pvpSpanishBuildings.reparentTo(render)
    pvpSpanishOcean.reparentTo(render)
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #Smasho Cave
    SmashoCave.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(130.79)
    Cat.setX(234.70)
    Cat.setZ(1.18)
    Cat.setH(-152)
    for i in range(len(audio)):
        audio[i].stop()
    audio[8].setLoop(True)
    audio[8].play()
    audio[8].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

pvpSpanishbutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=pvpSpanishTeleport)
pvpSpanishbutton.setPos(1.54,0,0.125)

textPlayer8 = TextNode('node name')
textPlayer8.setText("Isla de la Avaricia")
textNodePathPlayer8 = aspect2d.attachNewNode(textPlayer8)
textNodePathPlayer8.setScale(.16)
textNodePathPlayer8.reparentTo(pvpSpanishbutton)
textPlayer4.setTextColor(1,1,1,1)
textNodePathPlayer8.setPos(-0.50,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def portRoyalTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_portroyal.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.reparentTo(render)
    PRBuildings.reparentTo(render)
    PROcean.reparentTo(render)
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #Smasho Cave
    SmashoCave.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(-327.19)
    Cat.setX(-101.33)
    Cat.setZ(11.77)
    Cat.setH(351.15)
    for i in range(len(audio)):
        audio[i].stop()
    audio[7].setLoop(True)
    audio[7].play()
    audio[7].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

portRoyalbutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=portRoyalTeleport)
portRoyalbutton.setPos(1.54,0,0.375)

textPlayer9 = TextNode('node name')
textPlayer9.setText("Port Royal")
textNodePathPlayer9 = aspect2d.attachNewNode(textPlayer9)
textNodePathPlayer9.setScale(.16)
textNodePathPlayer9.reparentTo(portRoyalbutton)
textPlayer9.setTextColor(1,1,1,1)
textNodePathPlayer9.setPos(-0.35,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def ravensCoveTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_ravensCove.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = True
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.reparentTo(render)
    RavensBuildings.reparentTo(render)
    RavensOcean.reparentTo(render)
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #Smasho Cave
    SmashoCave.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(-18.34)
    Cat.setX(371.03)
    Cat.setZ(6.64)
    Cat.setH(-198.33)
    for i in range(len(audio)):
        audio[i].stop()
    audio[9].setLoop(True)
    audio[9].play()
    audio[9].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

ravensCovebutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=ravensCoveTeleport)
ravensCovebutton.setPos(1.54,0,0.25)

textPlayer10 = TextNode('node name')
textPlayer10.setText("Raven's Cove")
textNodePathPlayer10 = aspect2d.attachNewNode(textPlayer10)
textNodePathPlayer10.setScale(.16)
textNodePathPlayer10.reparentTo(ravensCovebutton)
textPlayer10.setTextColor(1,1,1,1)
textNodePathPlayer10.setPos(-0.40,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def outcastTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_tormenta.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.reparentTo(render)
    OutcastBuildings.reparentTo(render)
    OutcastOcean.reparentTo(render)
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(152.33)
    Cat.setX(73.95)
    Cat.setZ(3.54)
    Cat.setH(-363.87)
    for i in range(len(audio)):
        audio[i].stop()
    audio[10].setLoop(True)
    audio[10].play()
    audio[10].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

outcastbutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=outcastTeleport)
outcastbutton.setPos(1.54,0,0.5)


textPlayer11 = TextNode('node name')
textPlayer11.setText("Outcast Isle")
textNodePathPlayer11 = aspect2d.attachNewNode(textPlayer11)
textNodePathPlayer11.setScale(.16)
textNodePathPlayer11.reparentTo(outcastbutton)
textPlayer11.setTextColor(1,1,1,1)
textNodePathPlayer11.setPos(-0.38,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def cutthroatTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_cutthroat.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.reparentTo(render)
    CutthroatBuildings.reparentTo(render)
    CutthroatOcean.reparentTo(render)
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(151.28)
    Cat.setX(504.49)
    Cat.setZ(13.72)
    Cat.setH(114.24)
    for i in range(len(audio)):
        audio[i].stop()
    audio[11].setLoop(True)
    audio[11].play()
    audio[11].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

cutthroatbutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=cutthroatTeleport)
cutthroatbutton.setPos(1.54,0,0.625)


textPlayer12 = TextNode('node name')
textPlayer12.setText("Cutthroat Isle")
textNodePathPlayer12 = aspect2d.attachNewNode(textPlayer12)
textNodePathPlayer12.setScale(.16)
textNodePathPlayer12.reparentTo(cutthroatbutton)
textPlayer12.setTextColor(1,1,1,1)
textNodePathPlayer12.setPos(-0.43,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def rumRunnerTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_rum_runners.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.reparentTo(render)
    RumrunnerBuildings.reparentTo(render)
    RumrunnerOcean.reparentTo(render)
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(183.48)
    Cat.setX(-25.21)
    Cat.setZ(2.49)
    Cat.setH(11.61)
    for i in range(len(audio)):
        audio[i].stop()
    audio[12].setLoop(True)
    audio[12].play()
    audio[12].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

rumRunnerbutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=rumRunnerTeleport)
rumRunnerbutton.setPos(1.54,0,0.75)

textPlayer13 = TextNode('node name')

"""mfw wrong island name; im gonna keep it like this because its funny"""

textPlayer13.setText("Rumrunner's Island")
textNodePathPlayer13 = aspect2d.attachNewNode(textPlayer13)
textNodePathPlayer13.setScale(.16)
textNodePathPlayer13.reparentTo(rumRunnerbutton)
textPlayer13.setTextColor(1,1,1,1)
textNodePathPlayer13.setPos(-0.60,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def tormentaTeleport():
    pvpfrenchbutton.hide()
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    tormentabutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_outcast_island.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = True
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.reparentTo(render)
    TormentaBuildings.reparentTo(render)
    TormentaOcean.reparentTo(render)
    #pvpFrench
    pvpFrenchModel.detachNode()
    pvpFrenchBuildings.detachNode()
    pvpFrenchOcean.detachNode()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(-134.57)
    Cat.setX(401.8)
    Cat.setZ(3.67)
    Cat.setH(437.23)
    for i in range(len(audio)):
        audio[i].stop()
    audio[13].setLoop(True)
    audio[13].play()
    audio[13].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

tormentabutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=tormentaTeleport)
tormentabutton.setPos(1.54,0,-0.88)


textPlayer14 = TextNode('node name')
textPlayer14.setText("Isla Tormenta")
textNodePathPlayer14 = aspect2d.attachNewNode(textPlayer14)
textNodePathPlayer14.setScale(.16)
textNodePathPlayer14.reparentTo(tormentabutton)
textPlayer14.setTextColor(1,1,1,1)
textNodePathPlayer14.setPos(-0.40,0,.1)


"""I'm not gonna bother making Destroyer quality comments for all of these telport functions, because
they're all basically the same thing, just for each of the islands. But it is basically hiding the GUI,
putting up the respective loading screen, setting the skybox, setting the caves (this landwalker has SOME of the caves, but
not all of them and has flags to set them based on the island you're on), setting the enemies (yes, it does this for all of the telport functions), 
setting all of the nodes for all of the islands (all of the models are loaded in already but are attached and detached as needed), sets your spawn,
sets the music being played, and then finally shows the GUI again and gets rid of the loading screen.

Actually, to stay true to the spirit of this landwalker, I'll literally just copy - paste this comment blocks for each of the telport functions lmao."""

def pvpFrenchTeleport():
    tortugabutton.hide()
    devilsbutton.hide()
    cubabutton.hide()
    delFuegobutton.hide()
    cangrejosbutton.hide()
    driftwoodbutton.hide()
    kingsheadbutton.hide()
    pvpSpanishbutton.hide()
    portRoyalbutton.hide()
    ravensCovebutton.hide()
    outcastbutton.hide()
    cutthroatbutton.hide()
    rumRunnerbutton.hide()
    pvpfrenchbutton.hide()
    loadingImage1 = OnscreenImage(image = 'phase_2/maps/loadingscreen_porc.jpg', pos = (0, 20, .3), parent=render2d)
    loadingImage1.setScale(.7)
    loadingImage = loader.loadModel("phase_2/models/gui/loading_screen.bam")  
    loadingImage.reparentTo(aspect2d)      
    loadingImage.setPos(0, 0, 0.0)
    loadingImage.setScale(.21)
    sky.setPos(0,0,0)
    base.graphicsEngine.renderFrame()
    base.graphicsEngine.renderFrame()
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    Remington.detachNode()
    for i in range(0,6):
        Veteran[i].detachNode()
    for i in range(0,2):
        Guards[i].detachNode()
    ###############################
    #Tortuga
    TortugaModel.detachNode()
    TortugaOcean.detachNode()
    TortugaBuildings.detachNode()
    #PortRoyal
    PRModel.detachNode()
    PRBuildings.detachNode()
    PROcean.detachNode()
    #Devils
    DevilsModel.detachNode()
    DevilsBuildings.detachNode()
    DevilsOcean.detachNode()
    #Cuba
    CubaModel.detachNode()
    CubaBuildings.detachNode()
    CubaOcean.detachNode()
    #DelFuego
    delFuegoModel.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    #Cangrejos
    CangrejosModel.detachNode()
    CangrejosBuildings.detachNode()
    CangrejosOcean.detachNode()
    #Driftwood
    DriftwoodModel.detachNode()
    DriftwoodBuildings.detachNode()
    DriftwoodOcean.detachNode()
    #Kingshead
    KingsheadModel.detachNode()
    KingsheadBuildings.detachNode()
    KingsheadOcean.detachNode()
    #pvpSpanish
    pvpSpanishModel.detachNode()
    pvpSpanishBuildings.detachNode()
    pvpSpanishOcean.detachNode()
    #RavensCove
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    RavensOcean.detachNode()
    #Outcast
    OutcastModel.detachNode()
    OutcastBuildings.detachNode()
    OutcastOcean.detachNode()
    #Cutthroat
    CutthroatModel.detachNode()
    CutthroatBuildings.detachNode()
    CutthroatOcean.detachNode()
    #Rumrunners
    RumrunnerModel.detachNode()
    RumrunnerBuildings.detachNode()
    RumrunnerOcean.detachNode()
    #Tormenta
    TormentaModel.detachNode()
    TormentaBuildings.detachNode()
    TormentaOcean.detachNode()
    #pvpFrench
    pvpFrenchModel.reparentTo(render)
    pvpFrenchBuildings.reparentTo(render)
    pvpFrenchOcean.reparentTo(render)
    #pvpFrench
    pvpFrenchModel.show()
    pvpFrenchBuildings.show()
    pvpFrenchOcean.show()
    #CursedCaverns
    cursed_caverns.detachNode()
    #Grotto
    GrottoModel.detachNode()
    GrottoBuildings.detachNode()
    #BeckettsQuarry
    BeckettsQuarry.detachNode()
    #TheCatacombs
    TheCatacombs.detachNode()
    ###############################
    Cat.setY(-210.90)
    Cat.setX(-66.77)
    Cat.setZ(1.47)
    Cat.setH(1083.39)
    for i in range(len(audio)):
        audio[i].stop()
    audio[14].setLoop(True)
    audio[14].play()
    audio[14].setVolume(0.25)
    loadingImage1.removeNode()
    loadingImage.removeNode()
    tortugabutton.show()
    devilsbutton.show()
    cubabutton.show()
    delFuegobutton.show()
    cangrejosbutton.show()
    driftwoodbutton.show()
    kingsheadbutton.show()
    pvpSpanishbutton.show()
    portRoyalbutton.show()
    ravensCovebutton.show()
    outcastbutton.show()
    cutthroatbutton.show()
    rumRunnerbutton.show()
    tormentabutton.show()
    pvpfrenchbutton.show()


"""This code snippet generates the GUI button for the island's teleportation. It is the same code for
each of the teleport buttons. There's the different button models, the button positions, the command to teleport to said island,
the creation of the text node to put ontop of the GUI, attaching the textNode in panda's 2d aspect (so it doesnt attach to the camera i think),
scale, attaching to the GUI element, setting text color and position. Since this is the same for all the buttons, I'll also copy-paste this comment. """

pvpfrenchbutton = DirectButton(geom = (select.find("**/avatar_c_A_bottom"),
                                       select.find("**/avatar_c_A_bottom_over")),relief=None, scale=.4, command=pvpFrenchTeleport)
pvpfrenchbutton.setPos(1.54,0,-1.01)


textPlayer15 = TextNode('node name')
textPlayer15.setText("Ile d'Etable de Porc")
textNodePathPlayer15 = aspect2d.attachNewNode(textPlayer15)
textNodePathPlayer15.setScale(.16)
textNodePathPlayer15.reparentTo(pvpfrenchbutton)
textPlayer15.setTextColor(1,1,1,1)

"""It seems that when they were writing the buttons, they used the same base copy-paste code and changed
the X-position for some of them, but not for this one. I have no clue why they didn't do it for this
button, but whatever."""

"""I moved it a bit to the left to fix it, but if you want Pirates Online Rewritten purity,
all you have to do is change '-0.55' to '-0.4'."""

textNodePathPlayer15.setPos(-0.55,0,.1)


"""Finally, some new code. This is the function that loads in Cursed Caverns. The movement into Cursed Caverns
that calls this function is later on in the file. Again, not really anything special here."""

def CursedCaverns():
    sky.setPos(0,0,0)
    global cavernsoff
    cavernsoff = True
    global cavernson
    cavernson = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    cursed_caverns.reparentTo(render)
    for i in range(0,3):
        TormentaModel.detachNode()
        TormentaBuildings.detachNode()
        TormentaOcean.detachNode()
        BeckettsQuarry.detachNode()
        TheCatacombs.detachNode()
    Cat.setY(888.52)
    Cat.setX(24.29)
    Cat.setZ(325.37)
    Cat.setH(-542.63)

"""Functions for going back to tormenta out of Cursed Caverns. They went through the effort of making
two functions for this based off the tunnel you go through, but didn't think to do the same for
going IN to cursed caverns. Kinda funny if you ask me."""

def BackToTormenta1():
    sky.setPos(0,0,0)
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = True
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    cursed_caverns.detachNode()
    for i in range(0,3):
        TormentaModel.reparentTo(render)
        TormentaBuildings.reparentTo(render)
        TormentaOcean.reparentTo(render)
        BeckettsQuarry.detachNode()
        TheCatacombs.detachNode()
    Cat.setY(-220.56)
    Cat.setX(-280.93)
    Cat.setZ(12.58)
    Cat.setH(508.07)
    
def BackToTormenta2():
    sky.setPos(0,0,0)
    global cavernsoff
    cavernsoff = False
    global cavernson
    cavernson = True
    global grottooff
    grottooff = False
    global grottoon
    grottoon = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    cursed_caverns.detachNode()
    for i in range(0,3):
        TormentaModel.reparentTo(render)
        TormentaBuildings.reparentTo(render)
        TormentaOcean.reparentTo(render)
        BeckettsQuarry.detachNode()
        TheCatacombs.detachNode()
    Cat.setY(-18.9)
    Cat.setX(152.14)
    Cat.setZ(13.48)
    Cat.setH(248.54)

"""Grotto render code."""

def BarbossasGrotto():
    sky.setPos(0,0,0)
    global grottoon
    grottoon = False
    global grottooff
    grottooff = True
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    GrottoModel.reparentTo(render)
    GrottoBuildings.reparentTo(render)
    for i in range(0,3):
        DevilsModel.detachNode()
        DevilsBuildings.detachNode()
        BeckettsQuarry.detachNode()
        TheCatacombs.detachNode()
    Cat.setY(-141.89)
    Cat.setX(71.11)
    Cat.setZ(23.19)
    Cat.setH(30.26)

"""Code that runs when you leave Barbossa's Grotto"""

def BackToDevils():
    sky.setPos(0,0,0)
    global grottoon
    grottoon = True
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    DevilsModel.reparentTo(render)
    DevilsBuildings.reparentTo(render)
    for i in range(0,3):
        GrottoModel.detachNode()
        GrottoBuildings.detachNode()
        BeckettsQuarry.detachNode()
        TheCatacombs.detachNode()
    Cat.setY(234.25)
    Cat.setX(153.54)
    Cat.setZ(26.13)
    Cat.setH(335.64)

"""Beckett's Quarry render code."""

def beckettsQuarry():
    sky.setPos(0,0,0)
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = True
    global bOfPadresOn
    bOfPadresOn = True
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    delFuegoBuildings.detachNode()
    delFuegoOcean.detachNode()
    delFuegoModel.detachNode()
    TheCatacombs.detachNode()
    for i in range(0,3):
        BeckettsQuarry.reparentTo(render)
    Cat.setX(-600.80)
    Cat.setY(140.17)
    Cat.setZ(198.97)
    Cat.setH(268.12)

"""Code that runs when you leave Beckett's Quarry back to Padres del Fuego."""

def BackToPadres1():
    sky.setPos(0,0,0)
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = True
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = True
    global CatacombsOff
    CatacombsOff = False
    BeckettsQuarry.detachNode()
    TheCatacombs.detachNode()
    for i in range(0,3):
        delFuegoBuildings.reparentTo(render)
        delFuegoOcean.reparentTo(render)
        delFuegoModel.reparentTo(render)
    Cat.setX(-943.23)
    Cat.setY(-350.32)
    Cat.setZ(6.08)
    Cat.setH(14.19)

"""Okay so this is the code that brings you to Las Pulgas. You are apparently able to get here by
going through the entrance of Catacombs from Beckett's Quarry."""

def BackOfPadres():
    sky.setPos(0,0,0)
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = True
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    BeckettsQuarry.detachNode
    TheCatacombs.detachNode()
    for i in range(0,3):
        delFuegoBuildings.reparentTo(render)
        delFuegoOcean.reparentTo(render)
        delFuegoModel.reparentTo(render)
    Cat.setX(-292.30)
    Cat.setY(-625.25)
    Cat.setZ(37.27)
    Cat.setH(76.64)

"""Cave of Lost Souls!! You get to this by touching the door on Raven's Cove where it would be."""

def FoulbertoCave():
    sky.setPos(0,0,0)
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = True
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = False
    RavensOcean.detachNode()
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    SmashoCave.reparentTo(render)
    TheCatacombs.detachNode()
    Cat.setX(13.69)
    Cat.setY(-17.54)
    Cat.setZ(100.05)
    Cat.setH(19.25)

"""This code takes you to The Catacombs. No clue how you're supposed to get there since the teleports
for Padres don't work like that here (they're nonsensical)."""

def CatacombsTeleport():
    sky.setPos(0,0,0)
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = False
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = False
    global CatacombsOff
    CatacombsOff = True
    RavensOcean.detachNode()
    RavensModel.detachNode()
    RavensBuildings.detachNode()
    SmashoCave.detachNode()
    delFuegoOcean.detachNode()
    delFuegoBuildings.detachNode()
    delFuegoModel.detachNode()
    TheCatacombs.reparentTo(render)
    Cat.setX(-227.4562)
    Cat.setY(426.0312)
    Cat.setZ(-42.1891)
    Cat.setH(-96.7632)

"""This originally was called "BackToPadres1". If you were reading the above code, you can see why
this would be a problem."""

def BackToPadres2():
    sky.setPos(0,0,0)
    global grottoon
    grottoon = False
    global grottooff
    grottooff = False
    global bQuarryOn
    bQuarryOn = True
    global bQuarryOff
    bQuarryOff = False
    global bOfPadresOn
    bOfPadresOn = False
    global SmashoOn
    SmashoOn = False
    global CatacombsOn
    CatacombsOn = True
    BeckettsQuarry.detachNode()
    TheCatacombs.detachNode()
    for i in range(0,3):
        delFuegoBuildings.reparentTo(render)
        delFuegoOcean.reparentTo(render)
        delFuegoModel.reparentTo(render)
    Cat.setX(-712.737)
    Cat.setY(247.7662)
    Cat.setZ(18.2899)
    Cat.setH(-694.690)

"""This is the code that renders your nametag!!!! Epic Pirates Online Rewritten gaming. The best part
is that there's no filter so you can just put whatever the heck you want."""

text = TextNode('node name')

"""##### SET YOUR NAME HERE!!!!! #####"""

text.setText("Destroyer TLOPO")

"""##### SET YOUR NAME HERE!!!!! #####"""

textNodePath = aspect2d.attachNewNode(text)
textNodePath.setScale(.5)
textNodePath.reparentTo(Cat)
textNodePath.setPos(-1.5, 0, 7.1)
Impress = loader.loadFont('phase_2/models/fonts/BriosoPro_chipped_outline.bam')

"""This sets the text color for your player nametag. Right now it is that purplish-periwinkle color
that's used for crews... I think.
You can easily change it, but remember that it is using RGB values from 0 -> 1. This means you have
to make fractions out of 255 (255 / 255. 0 for example)
Remember that this is Python so it easily reads division like that so you don't have to worry about
converting it."""

text.setTextColor(0.9, 0.3, 0.9, 1)

"""So this code sets like a card that goes around your nametag. I don't know exactly what it does, but
I postulate that it's probably putting some effect around the player text, like a stroke or drop-shadow. If you change the Alpha-channel
for its color, you see a super ugly grey box (which makes sense since you can customize its color right there)."""

text.setCardColor(0.8, 0.8, 0.8, 0.001)
text.setCardAsMargin(.1, .2, .2, .1)
text.setCardDecal(True)

"""This code renders the GM tag. ooo aaaa."""

GM = loader.loadModel("phase_2/models/gui/gmLogo_tflip.bam")
GM.reparentTo(Cat)
GM.setScale(1)
GM.setPos(0, 0, 8.15)

"""This code renders the founders tag. Groovy."""

founder = loader.loadModel("phase_2/models/gui/toplevel_gui_founder.bam")
founder.reparentTo(aspect2d)
switch = founder.find("**/+SwitchNode")
switch.node().setVisibleChild(70)
founder.reparentTo(Cat)
founder.setScale(1.5)
founder.setPos(-1.75, 0, 7.25)

"""Walking sound effect. Epic."""

fswalk = loader.loadSfx('phase_2/audio/sfx_avatar_run_sandx2.ogg')


"""Some geometry code."""

geom = Cat.getGeomNode()
geom.getChild(0).setSx(1.0)
geom.getChild(0).setSy(1.0)
geom.getChild(0).setSz(1.0)
geom.getChild(0).setH(180)

offset = 3.2375

"""Code that sets the camera and the collisions. """

base.camera.reparentTo(Cat)
base.camera.setPos(0, -12.0 - offset, offset)
base.disableMouse()
wallBitmask = BitMask32(1)
floorBitmask = BitMask32(2)
base.cTrav = CollisionTraverser()

def getAirborneHeight():
    return offset + 0.025000000000000001
walkControls = GravityWalker(legacyLifter=True)
walkControls.setWallBitMask(wallBitmask)
walkControls.setFloorBitMask(floorBitmask)

"""Character walk speed!!!!!!!! These functions are panda default functions I believe."""

walkControls.setWalkSpeed(30.0, 30.0, 15.0, 80.0)
walkControls.initializeCollisions(base.cTrav, Cat, floorOffset=0.025, reach=4.0)
walkControls.setAirborneHeightFunc(getAirborneHeight)
walkControls.enableAvatarControls()
Cat.physControls = walkControls

"""This is the way they check for movement input. I added WASD support here which I have no clue why
it wasn't in this version since it was so easy to implement. Hey at least that makes for a new
Pirates Online Rewritten Daily Alpha Update Video!!!! """

def setWatchKey(key, input, keyMapName):
    def watchKey(active=True):
        if active == True:
            inputState.set(input, True)
            keyMap[keyMapName] = 1
        else:
            inputState.set(input, False)
            keyMap[keyMapName] = 0
    base.accept(key, watchKey, [True])
    base.accept(key+'-up', watchKey, [False])
 
keyMap = {'left':0, 'right':0, 'forward':0, 'backward':0, 'space':0}
 
setWatchKey('arrow_up', 'forward', 'forward')
setWatchKey('control-arrow_up', 'forward', 'forward')
setWatchKey('alt-arrow_up', 'forward', 'forward')
setWatchKey('shift-arrow_up', 'forward', 'forward')
setWatchKey('w', 'forward', 'forward')

setWatchKey('s', 'reverse', 'backward')
setWatchKey('arrow_down', 'reverse', 'backward')
setWatchKey('control-arrow_down', 'reverse', 'backward')
setWatchKey('alt-arrow_down', 'reverse', 'backward')
setWatchKey('shift-arrow_down', 'reverse', 'backward')

setWatchKey('a', 'turnLeft', 'left')
setWatchKey('arrow_left', 'turnLeft', 'left')
setWatchKey('control-arrow_left', 'turnLeft', 'left')
setWatchKey('alt-arrow_left', 'turnLeft', 'left')
setWatchKey('shift-arrow_left', 'turnLeft', 'left')

setWatchKey('d', 'turnRight', 'right')
setWatchKey('arrow_right', 'turnRight', 'right')
setWatchKey('control-arrow_right', 'turnRight', 'right')
setWatchKey('alt-arrow_right', 'turnRight', 'right')
setWatchKey('shift-arrow_right', 'turnRight', 'right')

setWatchKey('space', 'jump', 'space')


"""This code initalizes the movement states for the movement handling."""

movingNeutral, movingForward = (False, False)
movingRotation, movingBackward = (False, False)
movingJumping = False

"""This code makes it so your animation is looped while you are performing said movement.
movingNetural - idle
movingForward - forward movement
movingBackward - backward movement, tank style
movingRotation - character rotation, tank style
movingJumping - jump movement
This code takes all those states and loops the animations for them based on criteria like turning left or right,
jumping, walking, running, etc."""

def setMovementAnimation(loopName, playRate=1.0):
    global movingNeutral
    global movingForward
    global movingRotation
    global movingBackward
    global movingJumping
    if 'jump' in loopName:
        movingJumping = True
        movingForward = False
        movingNeutral = False
        movingRotation = False
        movingBackward = False
    elif loopName == 'run':
        movingJumping = False
        movingForward = True
        movingNeutral = False
        movingRotation = False
        movingBackward = False
    elif loopName == 'walk':
        movingJumping = False
        movingForward = False
        movingNeutral = False
        if playRate == -1.0:
            movingBackward = True
            movingRotation = False
    elif loopName == 'turnLeft1':
        movingJumping = False
        movingForward = False
        movingNeutral = False
        movingRotation = True
        movingBackward = False
    elif loopName == 'turnRight2':
        movingJumping = False
        movingForward = False
        movingNeutral = False
        movingRotation = True
        movingBackward = False
    elif loopName == 'neutral':
        movingJumping = False
        movingForward = False
        movingNeutral = True
        movingRotation = False
        movingBackward = False
    else:
        movingJumping = False
        movingForward = False
        movingNeutral = False
        movingRotation = False
        movingBackward = False
    ActorInterval(Cat, loopName, playRate=playRate).loop()
 
 
"""This is probably the meatiest part of the entire program. It handles all of the movement of your
pirate in the game. Which is a pretty major component when your entire game is just moving around."""

def handleMovement(task):
    global BackToTormenta1
    global BackToTormenta2
    global cavernsoff
    global cavernson
    global grottooff
    global grottoon
    global bQuarryOn
    global bQuarryOff
    global bOfPadresOn
    global CatacombsOn
    global CatacombsOff
    global BackToPadres2
    global CursedCaverns
    global SmashoOn

    """So all of this code is just looking at your character's position and then determining whether
    it is a valid coordinate for the tunnel transition."""

    if SmashoOn == True:
        if Cat.getY() < 495.19 and Cat.getY() > 486.17 and Cat.getX() < -98.66 and Cat.getX() > -108.04:
            FoulbertoCave()
    if cavernson == True:
        if Cat.getY() > -27 and Cat.getY() < 3 and Cat.getX() < 133 and Cat.getX() > 124:
            CursedCaverns()
        if Cat.getY() < -187 and Cat.getY() > -212 and Cat.getX() > -270 and Cat.getX() < -259:
            CursedCaverns()
    if cavernsoff == True:
        if Cat.getY() > 896 and Cat.getY() < 930  and Cat.getX() > 12 and Cat.getX() < 37:
            BackToTormenta1()
        if Cat.getY() < -784 and Cat.getY() > -824 and Cat.getX() < 311 and Cat.getX() > 278:
            BackToTormenta2()
    global barbossasGrotto
    if grottoon == True:
        if Cat.getY() < 228.56 and Cat.getY() > 218 and Cat.getX() > 131.67 and Cat.getX() < 164.49:
            BarbossasGrotto()
    if grottooff == True:
        if Cat.getY() < -155 and Cat.getY() >  -174 and Cat.getX() > 72.83 and Cat.getX() < 100:
            BackToDevils()
    global PadresCaves
    if bQuarryOn == True:
        if Cat.getY() < -351.63 and Cat.getY() > -366.14 and Cat.getX() > -950.75 and Cat.getX() < -924.17:
            beckettsQuarry()
    if bQuarryOff == True:
        if Cat.getY() < 148.54 and Cat.getY() > 120.14 and Cat.getX() > -622 and Cat.getX() < -611.81:
            BackToPadres1()
    if bOfPadresOn == True:
        if Cat.getY() < 532.58 and Cat.getY() > 531.55 and Cat.getX() > 37.07 and Cat.getX() < 49.10:
            BackOfPadres()
    if CatacombsOn == True:
        if Cat.getY() <  239.2859 and Cat.getY() > 228.5411 and Cat.getX() > -720.2208 and Cat.getX() < -691.6280:
            CatacombsTeleport()
    if CatacombsOff == True:
        if Cat.getY < 441.411 and Cat.getY > 430.9685 and Cat.getX > -239.598 and Cat.getX <  -229.6136:
            BackToPadres2()

    """This is the iconic code that locks the veterans to your position when you get close to them. When you look at the code for it,
    it IS literally just doing that. Which is funny. I don't know why they didn't just remove this when releasing the landwalker, but whatever."""

    for i in range(0,6):
        if (Cat.getY()) < Veteran[i].getY()+10 and (Cat.getY()) > Veteran[i].getY()-10 and (Cat.getX()) < Veteran[i].getX()+10 and (Cat.getX()) > Veteran[i].getX()-10 and (Cat.getZ()) < Veteran[i].getZ()+10 and (Cat.getZ()) > Veteran[i].getZ()-10:
            Veteran[i].setPos(Cat.getPos())
            Veteran[i].loop("walk")

    """Uhhh I have no clue when this happens, but at these very specific XYZ coordinates, it will print to the console "Jail!"
    Let me know if you find out where this occurs specifically because I can imagine that it happens at a certain point while walking
    on one of the islands, I just dont know which because someone didnt comment the code...."""

    if (Cat.getY()) < 220 and (Cat.getY()) > 210 and (Cat.getX()) < 260 and (Cat.getX()) > 250 and (Cat.getZ()) < 35 and (Cat.getZ()) > 25:
        print("Jail!")

    
    """All of this code is handling the movement in regard to what animations play and sound effects
    and such."""

    global movingNeutral, movingForward
    global movingRotation, movingBackward, movingJumping

    """Well this is the code for jumping. As you can see it considers jumping while you are moving to
    be different than just jumping up and down. Honestly you could probably fix the run SFX bug here
    by just removing that audio from playing when you are jumping and moving. It has different code
    for if your key inputs have the other movement keys or not AND also the movingJumping state."""

    if keyMap['space'] == 1:
        if keyMap['forward'] or keyMap['backward'] or keyMap['left'] or keyMap['right']:
            if movingJumping == False:
                if Cat.physControls.isAirborne:
                    setMovementAnimation('running-jump-idle')
                else:
                    if keyMap['forward']:
                        if movingForward == False:
                            setMovementAnimation('run')
                    elif keyMap['backward']:
                        if movingBackward == False:
                            setMovementAnimation('walk', playRate=-1.0)
                    elif keyMap['left']:
                        if movingRotation == False:
                            setMovementAnimation('turnLeft1', playRate=1.0)
                    elif keyMap['right']:
                        if movingRotation == False:
                            setMovementAnimation('turnRight2', playRate=1.0)
            else:
                if not Cat.physControls.isAirborne:
                    if keyMap['forward']:
                        if movingForward == False:
                            setMovementAnimation('run')
                    elif keyMap['backward']:
                        if movingBackward == False:
                            setMovementAnimation('walk', playRate=-1.0)
                    elif keyMap['left']:
                        if movingRotation == False:
                            setMovementAnimation('turnLeft1', playRate=1.0)
                    elif keyMap['right']:
                        if movingRotation == False:
                            setMovementAnimation('turnRight2', playRate=1.0)
        else:
            if movingJumping == False:
                if Cat.physControls.isAirborne:
                    setMovementAnimation('running-jump-idle')
                else:
                    if movingNeutral == False:
                        setMovementAnimation('neutral')
            else:
                if not Cat.physControls.isAirborne:
                    if movingNeutral == False:
                        setMovementAnimation('neutral')


        """Forward movement!!!"""

    elif keyMap['forward'] == 1:
        if movingForward == False:
            if not Cat.physControls.isAirborne:
                setMovementAnimation('run')
                fswalk.setLoop(True)
                fswalk.play()
                fswalk.setVolume(0.125)

        """Backward movement!!!"""

    elif keyMap['backward'] == 1:
        if movingBackward == False:
            if not Cat.physControls.isAirborne:
                setMovementAnimation('walk', playRate=-1.0)

        """Left movement!!!"""

    elif keyMap['left']: 
        if movingRotation == False:
            if not Cat.physControls.isAirborne:
                setMovementAnimation('turnLeft1', playRate=1.0)

        """Right movement!!!"""

    elif keyMap['right']:
        if movingRotation == False:
            if not Cat.physControls.isAirborne:
                setMovementAnimation('turnRight2', playRate=1.0)

        """idle :-("""

    else:
        if not Cat.physControls.isAirborne:
            if movingNeutral == False:
                setMovementAnimation('neutral')
                fswalk.stop()
    return Task.cont

"""Gotta add that stuff above to the TaskManager ofc!!!"""

base.taskMgr.add(handleMovement, 'controlManager')

"""Collision code. Not much else to say here."""

def collisionsOn():
    Cat.physControls.setCollisionsActive(True)
    Cat.physControls.isAirborne = True
def collisionsOff():
    Cat.physControls.setCollisionsActive(False)
    Cat.physControls.isAirborne = True
def toggleCollisions():
    if Cat.physControls.getCollisionsActive():
        Cat.physControls.setCollisionsActive(False)
        Cat.physControls.isAirborne = True
    else:
        Cat.physControls.setCollisionsActive(True)
        Cat.physControls.isAirborne = True
Cat.collisionsOn = collisionsOn
Cat.collisionsOff = collisionsOff
Cat.toggleCollisions = toggleCollisions


"""This makes it so that the character we defined in the beginning is the playable character."""

localAvatar = Cat
base.localAvatar = localAvatar
localAvatar.physControls.placeOnFloor()


"""Don't know what this is from. It doesn't seem to do anything in the code. In fact, I think this was
ripped from Toontown. I mean, what else uses the term "TTC"? """

class EnvironmentTTC():

    def __init__(self):
        #Create the dictionary for all the models
        self.modeldict = {}


offset = 3.2375

"""This is an unused code snippet that happens right when the game starts running. It looks like it's
just trying to print coordinates to the console output. Feel free to mess with it."""

def StartOfCords():
    print("Starting Prints")
    def Cordinates1(task):
        print(Cat.getX(),Cat.getY(),Cat.getZ(),Cat.getH())
        return task.again
    myTask = taskMgr.doMethodLater(0.00000001, Cordinates1, 'print pos')


"""Okay so this is super funny. The game is loading in ALL of these models when you load into the
landwalker. Yes, even if you're just on Tortuga. This results in the game having a pretty slow
start up. However, since they are all loaded in for the entire runtime of the program,
this also means that loading into the locations using the teleports is very fast."""

#Tortuga
TortugaOcean = loader.loadModel("phase_5/models/islands/pir_m_are_isl_tortuga_ocean.bam")
TortugaModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_tortuga.bam')
TortugaBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_tortuga.bam')

#DevilsAnvil
DevilsOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_devilsAnvil_ocean.bam')
DevilsModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_devilsAnvil.bam')
DevilsBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_devilsAnvil.bam')

#Cuba
CubaModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_cuba.bam')
CubaBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_cuba.bam')
CubaOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_cuba_ocean.bam')

#DelFuego
delFuegoModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_delFuego.bam')
delFuegoBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_delFuego.bam')
delFuegoOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_delFuego_ocean.bam')

#Cangrejos
CangrejosModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_cangrejos.bam')
CangrejosBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_cangrejos.bam')
CangrejosOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_cangrejos_ocean.bam')

#Driftwood
DriftwoodModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_driftwood.bam')
DriftwoodBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_driftwood.bam')
DriftwoodOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_driftwood_ocean.bam')

#Kinghead
KingsheadModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_kingshead.bam')
KingsheadBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_kingshead.bam')
KingsheadOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_kingshead_ocean.bam')

#Spanish PVP
pvpSpanishModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_pvpSpanish.bam')
pvpSpanishBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_pvpSpanish.bam')
pvpSpanishOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_pvpSpanish_ocean.bam')

#Port Royal
PRModel = loader.loadModel('phase_4/models/islands/pir_m_are_isl_portRoyal.bam')
PRBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_portRoyal.bam')
PROcean = loader.loadModel('phase_4/models/islands/pir_m_are_isl_portRoyal_ocean.bam')

#Ravens Cove
RavensModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_ravensCove.bam')
RavensBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_ravensCove.bam')
RavensOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_ravensCove_ocean.bam')

#Outcast
OutcastModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_outcast.bam')
OutcastBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_outcast.bam')
OutcastOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_outcast_ocean.bam')

#Cutthroat
CutthroatModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_cutthroat.bam')
CutthroatBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_cutthroat.bam')
CutthroatOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_cutthroat_ocean.bam')

#Rumrunner
RumrunnerModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_rumRunner.bam')
RumrunnerBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_rumRunner.bam')
RumrunnerOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_rumRunner_ocean.bam')

#Tormenta
TormentaModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_tormenta.bam')
TormentaBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_tormenta.bam')
TormentaOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_tormenta_ocean.bam')

#Ile d'Etable de Porc
pvpFrenchModel = loader.loadModel('phase_5/models/islands/pir_m_are_isl_pvpFrench.bam')
pvpFrenchBuildings = loader.loadModel('phase_4/models/islands/pir_m_are_bui_pvpFrench.bam')
pvpFrenchOcean = loader.loadModel('phase_5/models/islands/pir_m_are_isl_pvpFrench_ocean.bam')

#Cursed Caverns
cursed_caverns = loader.loadModel('phase_4/models/caves/pir_m_are_cav_cursed_caverns.bam')
#Barbossas Grotto
GrottoModel = loader.loadModel('phase_4/models/caves/pir_m_are_cav_barbossa.bam')
GrottoBuildings = loader.loadModel('phase_4/models/caves/pir_m_are_cav_barbossa_bui.bam')
#BeckettsQuarry
BeckettsQuarry = loader.loadModel("phase_4/models/caves/pir_m_are_cav_quarry.bam")
#FoulbertoCave
SmashoCave = loader.loadModel('phase_4/models/caves/pir_m_are_cav_smasho.bam')
#The Catacombs
TheCatacombs = loader.loadModel('phase_4/models/caves/pir_m_are_cav_catacombs.bam')

########################################################################################################
#Fix that water
#Tormenta Water
TormOColor = loader.loadTexture("phase_3/maps/pir_t_are_isl_tormenta_ocean.jpg")
TormentaOcean.findAllMatches("**/water_color").setTexture(TormOColor,1)
TormentaOcean.findAllMatches("**/water_alpha").hide()
#Port Royal Water
PROColor = loader.loadTexture("phase_4/maps/pir_t_are_isl_portRoyal_ocean.jpg")
PROcean.findAllMatches("**/water_color").setTexture(PROColor,1)
PROcean.findAllMatches("**/water_alpha").hide()
PROcean.findAllMatches("**/sandfloor").hide()
PRModel.findAllMatches("**/minimap_0").hide()
#Ravens Cove Water
RCOColor = loader.loadTexture("phase_3/maps/pir_t_are_isl_ravensCove_ocean.jpg")
RavensOcean.findAllMatches("**/water_color").setTexture(RCOColor,1)
RavensOcean.findAllMatches("**/water_alpha").hide()
RavensOcean.findAllMatches("**/sandfloor").hide()
RavensModel.findAllMatches("**/minimap_0").hide()
#Rumrunner Water
RROColor = loader.loadTexture("phase_5/maps/pir_t_are_isl_rumRunner_ocean.jpg")
RumrunnerOcean.findAllMatches("**/water_color").setTexture(RROColor,1)
RumrunnerOcean.findAllMatches("**/water_alpha").hide()
RumrunnerOcean.findAllMatches("**/sandfloor").hide()
#Kingshead Water
KOColor = loader.loadTexture("phase_5/maps/pir_t_are_isl_kingshead_ocean.jpg")
KingsheadOcean.findAllMatches("**/water_color").setTexture(KOColor,1)
KingsheadOcean.findAllMatches("**/water_alpha").hide()
KingsheadOcean.findAllMatches("**/sandfloor").hide()
#Cuba Water
COColor = loader.loadTexture("phase_3/maps/pir_t_are_isl_cuba_ocean.jpg")
CubaOcean.findAllMatches("**/water_color").setTexture(COColor,1)
CubaOcean.findAllMatches("**/water_alpha").hide()
CubaOcean.findAllMatches("**/sandfloor").hide()
CubaOcean.findAllMatches("**/water_alpha_swamp").hide()
CubaOcean.findAllMatches("**/water_color_swamp").hide()
CubaOcean.findAllMatches("**/water_swamp_ns").hide()
CubaModel.findAllMatches("**/minimap_0").hide()
#Devils Anvil Water
DAOColor = loader.loadTexture("phase_3/maps/pir_t_are_isl_devilsAnvil_ocean.jpg")
DevilsOcean.findAllMatches("**/water_color").setTexture(DAOColor,1)
DevilsOcean.findAllMatches("**/water_alpha").hide()
DevilsOcean.findAllMatches("**/sandfloor").hide()
#Spanish Water
SOColor = loader.loadTexture("phase_5/maps/pir_t_are_isl_pvpSpanish_ocean.jpg")
pvpSpanishOcean.findAllMatches("**/water_color").setTexture(SOColor,1)
pvpSpanishOcean.findAllMatches("**/water_alpha").hide()
pvpSpanishOcean.findAllMatches("**/sandfloor").hide()
#Cutthroat Water
CTOColor = loader.loadTexture("phase_5/maps/pir_t_are_isl_cutthroat_ocean.jpg")
CutthroatOcean.findAllMatches("**/water_color").setTexture(CTOColor,1)
CutthroatOcean.findAllMatches("**/water_alpha").hide()
CutthroatOcean.findAllMatches("**/sandfloor").hide()
#Driftwood Water
DWOColor = loader.loadTexture("phase_5/maps/pir_t_are_isl_driftwood_ocean.jpg")
DriftwoodOcean.findAllMatches("**/water_color").setTexture(DWOColor,1)
DriftwoodOcean.findAllMatches("**/water_alpha").hide()
DriftwoodOcean.findAllMatches("**/sandfloor").hide()
#Outcast Water
OOColor = loader.loadTexture("phase_3/maps/pir_t_are_isl_outcast_ocean.jpg")
OutcastOcean.findAllMatches("**/water_color").setTexture(OOColor,1)
OutcastOcean.findAllMatches("**/water_alpha").hide()
OutcastOcean.findAllMatches("**/sandfloor").hide()
#Cangrejos Water
CangreOColor = loader.loadTexture("phase_5/maps/pir_t_are_isl_driftwood_ocean.jpg")
CangrejosOcean.findAllMatches("**/water_color").setTexture(CangreOColor,1)
CangrejosOcean.findAllMatches("**/water_alpha").hide()
CangrejosOcean.findAllMatches("**/sandfloor").hide()
#Padres Water
PadOColor = loader.loadTexture("phase_5/maps/pir_t_are_isl_delFuego_ocean.jpg")
delFuegoOcean.findAllMatches("**/water_color").setTexture(PadOColor)
delFuegoOcean.findAllMatches("**/water_alpha").hide()
delFuegoOcean.findAllMatches("**/sandfloor").hide()
#Ile d'Etable de Porc Water
IleColor = loader.loadTexture("phase_5/maps/pir_t_are_isl_pvpFrench_ocean.jpg")
pvpFrenchOcean.findAllMatches("**/water_color").setTexture(IleColor)
pvpFrenchOcean.findAllMatches("**/water_alpha").hide()
pvpFrenchOcean.findAllMatches("**/sandfloor").hide()
####################################################################
#Remove those decorations!

"""This only gets rid of the decorations on the buildings. The other decorations
are still there, such as the invasion stuff and the snowmen."""

#Tortuga
TortugaBuildings.findAllMatches("**/holiday").hide()
TortugaBuildings.findAllMatches("**/extraData").hide()
TortugaBuildings.findAllMatches("**/WinterFestival").hide()
#TortugaBuildings.findAllMatches("**/Section-beach_05/high/lod_low/").hide()
#Port Royal
PRBuildings.findAllMatches("**/holiday").hide()
PRBuildings.findAllMatches("**/extraData").hide()
PRBuildings.findAllMatches("**/WinterFestival").hide()

########################################################################################################

"""This is all the audio the landwalker uses. Yes, this means you could just replace their paths if you
wanted to for excellent fun."""

devilsaudio = base.loader.loadSfx("phase_5/audio/music_devils_anvil_alt.mp3")
tortugaaudio = base.loader.loadSfx("phase_5/audio/music_tortuga.mp3")
cangrejosaudio = base.loader.loadSfx("phase_5/audio/music_cangrejos.mp3")
cubaaudio = base.loader.loadSfx("phase_5/audio/music_cuba.mp3")
padresaudio = base.loader.loadSfx("phase_5/audio/music_madre_del_fuego.mp3")
driftwoodaudio = base.loader.loadSfx("phase_5/audio/music_driftwood.mp3")
kingsheadaudio = base.loader.loadSfx("phase_5/audio/music_kingshead.mp3")
portroyalaudio = base.loader.loadSfx("phase_4/audio/music_port_royal.mp3")
spanishaudio = base.loader.loadSfx("phase_5/audio/music_isla_de_porc.mp3")
ravensaudio = base.loader.loadSfx("phase_5/audio/music_ravens_cove_night.mp3")
outcastaudio = base.loader.loadSfx("phase_5/audio/music_outcast.mp3")
cutthroataudio = base.loader.loadSfx("phase_5/audio/music_cutthroat.mp3")
rumrunneraudio = base.loader.loadSfx("phase_5/audio/music_rumrunner.mp3")
tormentaaudio = base.loader.loadSfx("phase_5/audio/music_tormenta.mp3")
frenchaudio = base.loader.loadSfx("phase_5/audio/music_ile_detable.mp3")

"""They would get points deducted for code readability in their 100 level computer science course."""

audio = [devilsaudio, tortugaaudio, cangrejosaudio, cubaaudio, padresaudio, driftwoodaudio, kingsheadaudio, portroyalaudio, spanishaudio, ravensaudio, outcastaudio, cutthroataudio, rumrunneraudio, tormentaaudio, frenchaudio]

"""This sets the font for all of the teleport buttons on the side.
The "Impress" font was first initialized at the creation of the player nametag, so if you went there,
you could change the font for both the nametag for the player and here."""

textPlayer15.setFont(Impress)
textPlayer14.setFont(Impress)
textPlayer13.setFont(Impress)
textPlayer12.setFont(Impress)
textPlayer11.setFont(Impress)
textPlayer10.setFont(Impress)
textPlayer9.setFont(Impress)
textPlayer8.setFont(Impress)
textPlayer7.setFont(Impress)
textPlayer6.setFont(Impress)
textPlayer5.setFont(Impress)
textPlayer4.setFont(Impress)
textPlayer3.setFont(Impress)
textPlayer2.setFont(Impress)
textPlayer1.setFont(Impress)
#text1.setFont(Impress)
text.setFont(Impress)

"""Debug Input Keys - These are things I added for my own usage, but hey if you want to use them, feel free!
I go into detail on each of the different keys where their handler methods are defined. There's F8, F9, F10,
F11, and F12. Each of them have their own functions and quirks."""

"""I have this code snippet here because it is associated with the F9 key. It just updates the debug GUI for
character position / angle."""

def updateOnScreenDebug(task):
 
    onScreenDebug.add('Avatar Position', localAvatar.getPos())
    onScreenDebug.add('Avatar Angle', localAvatar.getHpr())
 
    return Task.cont

class ListenerObject(DirectObject.DirectObject):
    def __init__(self):
        self.state = 1
        self.otherState = 1
        self.gamingState = 1
        self.oobeState = 1
        self.accept('f12', self.handleF12)
        self.accept('f11', self.handleF11)
        self.accept('f10', self.handleF10)
        self.accept('f9', self.handleF9)
        self.accept('f8', self.handleF8)
    
    """This is code to give yourself some debug information."""

    """F8 -> Enables/Disables OOBE

    For context, OOBE is the camera system that Panda3D has. If you ever tinkered with bam or egg files with Panda,
    then you will know how it works. You can pan the camera while holding LMB, rotate with MMB, and zoom with RMB.

    This TECHNICALLY works. However Panda doesn't like that its happening because of the billboards in the game.
    (These are the nametags for the sergeants and the veterans that I cleaned up earlier in the code.)
    
    A neat bonus of this hotkey is that if you royally mess up your camera while using OOBE, you can just turn
    it off and turn it back on again and it's fixed! WOW!
    
    Oh I forgot to mention. For some reason, you have to press F8 twice for each time you want to enable / disable
    OOBE. I can try to debug this so it actually works as intended, but honestly it's kind of charming and adds to
    this project if it remains broken, so I didn't fix it."""

    def handleF8(self):
        if self.oobeState:
            self.oobeState = 0
            base.disableMouse()
        else:
            self.oobeState = 1
            base.oobe()


    """F9 -> Adds Character Positioning Information"""

    def handleF9(self):
        if onScreenDebug.enabled:
            onScreenDebug.enabled = False
        else:
            onScreenDebug.enabled = True


    """F10 -> Puts Character into green-screen instance
    (in the code, it is doing that through teleporting you in cangrejos and setting the model to be hidden and changing the BG color
     as a result of that, cangrejos becomes invisible until you press it again; meaning the skybox is invisible if you teleport to other islands
     and the entire cangrejos island is invisible if you try to teleport to it using the cangrejos teleport button)"""
    
    def handleF10(self):
        if self.gamingState:
            cangrejosTeleport()
            CangrejosModel.hide()
            CangrejosBuildings.hide()
            CangrejosOcean.hide()
            sky.hide()
            base.setBackgroundColor(0,1,0,1)
            self.gamingState = 0
        else:
            cangrejosTeleport()
            CangrejosModel.show()
            CangrejosBuildings.show()
            CangrejosOcean.show()
            sky.show()
            base.setBackgroundColor(0.5,0.5,0.5,1)
            self.gamingState = 1
    
    """F11 -> Hide Character
    (in the code, it is just doing that, however its important to note that the nametag GUI is tied to the character so they also hide when hiding the character)
    (the character related GUI also hides with the other command)"""

    def handleF11(self):
        if self.otherState:
            Cat.hide()
            self.otherState = 0
        else:
            Cat.show()
            self.otherState = 1

    """F12 -> Hides GUI. Not much to say since it's just hiding and showing the GUI elements."""

    def handleF12(self):
        if self.state:
            tortugabutton.hide()
            devilsbutton.hide()
            cubabutton.hide()
            delFuegobutton.hide()
            cangrejosbutton.hide()
            driftwoodbutton.hide()
            kingsheadbutton.hide()
            pvpSpanishbutton.hide()
            portRoyalbutton.hide()
            ravensCovebutton.hide()
            outcastbutton.hide()
            cutthroatbutton.hide()
            rumRunnerbutton.hide()
            pvpfrenchbutton.hide()
            tormentabutton.hide()
            founder.hide()
            textNodePath.hide()
            GM.hide()
            self.state = 0
        else:
            tortugabutton.show()
            devilsbutton.show()
            cubabutton.show()
            delFuegobutton.show()
            cangrejosbutton.show()
            driftwoodbutton.show()
            kingsheadbutton.show()
            pvpSpanishbutton.show()
            portRoyalbutton.show()
            tormentabutton.show()
            ravensCovebutton.show()
            outcastbutton.show()
            cutthroatbutton.show()
            rumRunnerbutton.show()
            pvpfrenchbutton.show()
            founder.show()
            textNodePath.show()
            GM.show()
            self.state = 1

"""Call your classes !"""

ListenerObject()

"""This is the code that updates the on screen debug which I mapped to F9."""

base.taskMgr.add(updateOnScreenDebug, 'UpdateOSD')

"""There's a cute little panda 3d camera model that loads in by default if you don't hide it. You could
make some fun diagrams with it though for a school textbook.

I also made it so that the camera is in a more natural position relative to the character."""

camera.setZ(Cat.getZ() + 5)
camera.setY(Cat.getY() - 25)
camera.hide()

"""I call OOBE here so that the game has it on by default. You can then enable/disable it using the F8 debug key.
I personally prefer using it, but the option's there for anyone who doesn't want it. Just know that it disables
your mouse entirely, so you will only be able to rotate the camera with the movement keys then."""

base.oobe()

"""The game teleports you to Tortuga by default. This means you could just replace this function call
with any other function to start on a different island."""

tortugaTeleport()

"""This removes the loading screen at the start of the game."""

loadingImage.removeNode()
loadingImage1.removeNode()

"""Unused Rewritten development stuff."""

#StartOfCords()
#TortugaModel.place()
#Cat.place()

"""It's gamer time."""

run()