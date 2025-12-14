#script for the game

# --- settings ---
#define characters
define h = Character("head", who_color = "#bb2727")
define u = Character("???", who_color = "#8c5fe5")
define s = Character("Sophia", who_color = "#3d66bf", image = "sop")
define p = Character("Philo", who_color = "#f3de82", image = "phi")
#NPCs in brain
define a = Character("Voice A")
define b = Character("Voice B")
define c = Character("Voice C")
define au = Character("Author", who_color = "#8c5fe5")
define ah = Character("Asher")
define sister_video = Character("Sophia's sister in video")
define Asher = Character("Sister Asher")

#define variables
#f
#favors
define f_s = 0
define f_p = 0

#rk
#toutine_key
define rk_s = 0
define rk_p = 0

#e
#explore times
define e_1 = 0
define e_2 = 0
define e_3 = 0

#tp
#define night topics
#kichen topics
define tp_kp = 0
define tp_ks = 0
#library topics
define tp_lp = 0
define tp_ls = 0
#music classroom topics
define tp_mp = 0
define tp_ms = 0

#nt
#define whether night topic is finished
define nt_1 = 1
define nt_2 = 1

#rm
#define whether we can explore the room, we have 3 rooms after kitchen in day 1
#they are library, music classroom, gym
#after we go to that room, value change from 1 to 0, meaning we finished explore that room
#after explore music classroom, we can start to exploer gym
define rm_lib = 1
define rm_mus = 1
define rm_gym = 0

#define backgrounds
# Background Images Definition
image sky:
    "images/sky.png"
    zoom 1

image room:
    "images/start.png"
    zoom 2

image artroom:
    "images/art room.png"
    zoom 2

image gym:
    "images/gym.png"
    zoom 2

#the gym at night
image gym_2:
    "images/gym_2.png"
    zoom 2

#the gym on fire
image gym_3:
    "images/gym_3.png"
    zoom 2

image kitchen:
    "images/Kitchen.png"
    zoom 2

image lab:
    "images/lab.png"
    zoom 2

image lab_2:
    "images/lab_2.png"
    zoom 2

image library:
    "images/library_2.png"
    zoom 2

image music:
    "images/music classroom.png"
    zoom 2

image outside:
    "images/outside.png"
    zoom 2

image dorm_n:
    "images/dorm_n.png"
    zoom 2

image dorm_m:
    "images/dorm_m.png"
    zoom 2
    zoom 2

image d2n:
    "images/d2n.png"
    zoom 2  

image NE:
    "images/NE.png"
    zoom 1.1

image TE:
    "images/TE.png"
    zoom 1.1  

# Solid color for transitions/sleep
image dark = Solid("#000000")
#define character expression change transition
define config.say_attribute_transition = dissolve

#define character sprites
#sophia sprites #7
#back setting
image sop:
    "images/sophia_normal.png"
    zoom 0.9
    xanchor 0.5
    xpos 960
    yanchor 0.45
    ypos 1080
#normal
image sop nor:
    "images/sophia_normal.png"
    zoom 0.9
    xanchor 0.5
    xpos 960
    yanchor 0.45
    ypos 1080
#sophia afraid
image sop afr:
    "images/sophia_afraid.png"
    zoom 0.9
    xanchor 0.5
    xpos 960
    yanchor 0.45
    ypos 1080
#sophia amamzing
image sop ama:
    "images/sophia_amazing.png"
    zoom 0.9
    xanchor 0.5
    xpos 960
    yanchor 0.45
    ypos 1080
#sophia feel bad
image sop bad:
    "images/sophia_feelbad.png"
    zoom 0.9
    xanchor 0.5
    xpos 960
    yanchor 0.45
    ypos 1080
#sophia happy
image sop hap:
    "images/sophia_happy.png"
    zoom 0.9
    xanchor 0.5
    xpos 960
    yanchor 0.45
    ypos 1080
#sophia sad
image sop sad:
    "images/sophia_sad.png"
    zoom 0.9
    xanchor 0.5
    xpos 960
    yanchor 0.45
    ypos 1080
#sophia shy
image sop shy:
    "images/sophia_shy.png"
    zoom 0.9
    xanchor 0.5
    xpos 960
    yanchor 0.45
    ypos 1080

#philo sprites #7
#back setting
image phi:
    "images/philo_normal.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.4
    ypos 1080
#normal
image phi nor:
    "images/philo_normal.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.4
    ypos 1080
#philo akwared
image phi akw:
    "images/philo_akwared.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.4
    ypos 1080
#phi angry
image phi ang:
    "images/philo_angry.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.4
    ypos 1080
#background images
image phi fun:
    "images/philo_makefun.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.4
    ypos 1080
#sad
image phi sad:
    "images/philo_sad.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.4
    ypos 1080
#smile
image phi smi:
    "images/philo_smile.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.4
    ypos 1080
#serious
image phi ser:
    "images/philo_serious.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.4
    ypos 1080

#define NPCs
image head:
    "images/head.png"
    zoom 0.6
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540

#define inside-images
image sun:
    "images/sun.png"
    zoom 0.6
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540

image moon:
    "images/moon.png"
    zoom 0.6
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540

image rice:
    "images/sophia_food.png"
    zoom 0.4
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540

image pot:
    "images/pot.png"
    zoom 0.4
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540   

image soup:
    "images/soup.png"
    zoom 0.4
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image cookbook:
    "images/cookbook.png"
    zoom 0.4
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image textbook:
    "images/textbook.png"
    zoom 0.4
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image key:
    "images/key.png"
    zoom 0.4
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image family:
    "images/family.png"
    zoom 0.8
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image asher:
    "images/asher.png"
    zoom 1.2
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image ashers:
    "images/ashers.png"
    zoom 0.9
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image diary:
    "images/diary.png"
    zoom 0.3
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image P_note:
    "images/P_note.png"
    zoom 0.7
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image S_note:
    "images/S_note.png"
    zoom 0.7
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image report:
    "images/report.png"
    zoom 1.1
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image chaotic:
    "images/chaotic.png"
    zoom 0.7
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image result:
    "images/result.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image two_1:
    "images/two_1.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image two_2:
    "images/two_2.png"
    zoom 0.5
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image note:
    "images/note.png"
    zoom 0.7
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image spoon:
    "images/spoon.png"
    zoom 1.0
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

image phone:
    "images/phone.png"
    zoom 0.6
    xanchor 0.5
    xpos 960
    yanchor 0.5
    ypos 540 

#define music 
define bgm = "audio/main.ogg"
define philo = "audio/philo.ogg"
define sophia = "audio/sophia_Collapse.ogg"
define end = "audio/true_end.ogg"
define night = "audio/night_talk.ogg"
define ne = "audio/NE.ogg"
define te = "audio/TE.ogg"

# --- Here is the START of the game!!! ---
#dream, meet head(tell you how to play the game), wake up
label start:
    
    "The most painful state of being is remembering the future you can no longer have. -- Soren Kierkegaard"

    play music bgm

    scene sky
    with fade

    show sun with dissolve
    "Do you still remember the very first story you heard as a child?"
    "No matter what the story was about, there was always a “Mr. Sun,” wasn't there?"
    "The hardworking Sun who rises early every day to gently wake the sleeping world."
    hide sun with dissolve
    show moon with dissolve
    "And when night falls, the soft and quiet Moon takes over his shift."
    "Whether grown-ups or children, we are all her carefully watched-over kids."
    "She tucks us in with a blanket made of stars and lulls the tired world to sleep."
    hide moon with dissolve
    b "Wait— that's not what the textbook says."
    c "The literature teacher said it's just personification, remember?"
    c "The physics teacher said the Sun is a star!"
    c "If anything, it's the Earth spinning like it's sunbathing on a beach, turning every side toward the warmth."
    c "And the Moon? She's the Sun's little follower, circling the Earth again and again."
    b "...What nonsense is this?"
    a "Stop, stop. So boring."
    a "I still want to believe in Mr. Sun and Ms. Moon, and that the Earth is the child loved by both."
    c "Enough fighting, we have an astronomy exam tomorrow!"
    c "Earth's rotation direction is— hey! Don't pretend you're studying to ignore me!"

    "You look up, imaging you are those kids who is talking abot the sky, the sun and moon. No, probably they are just prepare for their geograpphy exam."
    "You faintly hear the voices of children, and as you slowly open your eyes, their voices fade from your ears."
    "Your ears buzz, your vision turned dark. You wander forward without aim."

    scene dark
    with fade

    "Suddenly, your foot hits something— like a mound of sand— and a round object rolls away with a thud-thud-thud."
    h "OW! What was that for?!"
    "The strange round object yells at you."
    "Wait… what is that?"
    "A head?"
    show head
    with dissolve
    "Your drowsiness disappears instantly."
    "You subconsciously touched your own neck, finding your head still firmly in place."
    "Then... what on earth is this thing on the ground?"
    "You stare at the head— its face is shockingly familiar."
    "But, it's kind of fake? You can't tell the feeling. Just like start yourself in the mirror, you will find that figure unfamiliar."
    h "Who are you?"
    menu:
        "You are still confused, you decide to:"
        "pick the head up":
            show head: 
                zoom 1.3
            "You cupped it in your hands. You looked at her, and she looked back—human and head, staring blankly at one another."
        "Keep your distance":
            hide head
            with dissolve
            "You kept your distance, watching each other from afar."

    "To the best of your knowledge, a severed head had no business being this full of life."
    "Suddenly, the head broke the silence."
    menu:
        h "Hey, do you still remember anything?"
        "Who are you?":
            pass
        "Do you know me?":
            pass

    "The Head let out a sigh, as if relieved. Then she lifted her head—or rather, rolled slightly—to find a comfortable position to settle herself."
    h "I think I get it now. Just think of it as your soul swapping into a body!"
    h "Right now you possess my body, but my own soul was squeezed out by you, which is why I turned into a head."
    h "As for you, I don't know what your former body looked like either, so I have no way of knowing who you are."
    h "But, this is probably your dream? That's why our souls can communicate here."

    "" "You open your mouth to ask something—"
    "" "But the ground shakes violently."

    h "Oh crap. My—ah, wait, your body is about to wake up! If you run into anyone, just tell them you have amnesia!"
    h "I'll speak up again when it's important!"
    "You don't even have time to complain about receiving a quest before knowing what's going on."
    hide head
    with dissolve
    "The world shakes again—"
    "And when it settles, you open your eyes."

    jump s1

    return 

#meet two girls, plan to go to kitchen
label s1:
    scene black
    with Fade(1.0, 0.5, 1.0)

    u " Hello? Nihao? Konijiwa? Bonjour?"

    scene room
    with fade

    show phi
    with dissolve

    "A red-hair girl is staring at you with wide eyes."
    "You realize—you've finally woken from that chaotic dream."

    hide phi
    show phi fun
    with dissolve

    u "Ah! You're awake!"

    "She winks and waves someone over."

    show phi:
        xpos 500
    with dissolve

    show sop:
        xpos 1960 - 500
    with dissolve

    "You sit up slowly and see a black-haired girl nod gently at you."

    s nor "Hello. I'm Sophia, and this is Philo. We're taking shelter here."
    s nor "We found you passed out when we arrived. Are you feeling okay?"
    
    menu:
        "You stare at them cautiously, but then you remember your amnesia."
        "It seems neither of these girls recognizes you—or rather, they don't recognize the appearance of this body."
        "\"…Where am I?\"":
            s ama "You don't remember coming here? This is a High School—you woke up right here!"
            menu: 
                "A High School?":
                    pass
        "\"Shelter?\"":
            s ama "You don't remember the {b}The Ashfall Event{/b}?"
            menu: 
                "\"Ashing… incident?\"":
                    pass

    show phi sad:
        xpos 700
    with dissolve
    show sop bad:
        xpos 1960 - 700
    with dissolve

    "The two girls exchange a look, and Sophia steps forward."
    s nor "I understand. A lot has happened, too fast fo anyone to react…"
    s nor "Are you saying you've lost your memory?"
    menu:
        "\"...\"":
            s hap "Don't worry. We're survivors too. We won't harm you."
        "\"…Yes.\"":
            s hap "Thank you for trusting us."

    show phi:
        xpos 500
    with dissolve
    
    show sop hap:
        xpos 1960 - 500
    with dissolve

    s nor "I know it's hard to tell your situation to a strainger."
    s nor "I'll explain what happened first."
    s nor "You should still remember your normal life, right? School, work, family, friends…"
    menu:
        "nod":
            pass
    p fun "But everything was destroyed in the Ashing Incident!"
    p nor "One morning, people woke up and found piles of ash where their families used to be."
    p nor "Everyone online started calling it the Ashing Incident."
    p fun "And soon after, more and more people became ash."
    p nor "Well, I'm a student here, you know? So when I found out everyone was gone, I wanted to head out and take a look."
    p fun "That's when I ran into Sophia. She told me... there's nobody left in the outside world, either."
    s nor "And now, you. The third living human we've found."
    "You open your mouth to ask something, but your stomach growls loudly."
    p fun "Haha! Your stomach speaks the truth!"
    p smi "Sophia and I were just about to check the Kitchen. Wanna come?"

    "You don't know if you should trust these girls."
    "Waking up in complete confusion—with a strange head, in a strange place, and no memory of how you got here—"
    "It's all enough to make your head spin."
    h "Hey, can you hear me?"
    "Just then, the Head shouted inside your brain, giving you a start."
    h "Hehe, it's me. No wait, you're hungry, aren't you? Why not go eat with them? You can just chat on the way."
    h "If you realize that they are weird people, you can just slip away, right? Either way, you've got nothing to lose."

    menu:
        "Alright.":
            pass

    "It seems that the Head, as the original owner of this body, has her consciousness connected to yours. Since that's the case, you are now bound by a shared fate."

    "The Head is right. You feel the hunger gnawing at you, too. Since the two girls are so enthusiastic, you decide to eat first before planning your next step."

    jump kitchen
    return

#day 1 morning, kitchen
label kitchen:  

    scene outside
    with fade

    stop bgm fadeout 1.0
    play music philo fadeout 1.0 fadein 1.0

    $tp_kp = 1
    $tp_ks = 1

    "On the way—"  

    show phi
    with dissolve

    p nor "So you really don't remember anything?"

    menu: 
        "\"...\"":
            pass

    "She leans right into your personal space, blinking up at you."
    "Her sense of personal distance is... questionable. But I don't really feel threatened."
    p nor "Well, as I just mentioned, I'm a high school student here."
    p fun "But Sophia is different—she's super serious."
    p nor " She comes here to find clues about her missing family member since her younger sister studies here."

    "You glance at Sophia. Her expression doesn't change at all." 
    "Her face was tense, ignoring the chatter around her, seemingly lost in deep thought."
    "You noticed the faint dark circles under her eyes."

    "Soon, the three of you push open the door of the Kitchen."
    scene kitchen
    with fade

    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    "The room is old, but the kitchen equipment is surprisingly intact."
    "Philo pulled a cookbook out of her bag and pointed to a page."
    p fun "Oh! I want to try making soup for everyone! My grandpa made it all the time. I know exactly what it should taste like~"
    s nor "Okay. I plan to check our supplies first. Given the situation, we might be staying at this school for a while."
    s nor "After that, I'll help prepare the main dish. How does that sound?"

    #call two direction
    menu:
        "You want to help:"
        "Philo":
            $f_p += 1
            call help_philo from _call_help_philo
        "Sophia":
            $f_s += 1
 
            call help_sophia from _call_help_sophia

    #then come back
    "Soon, lunch is ready."

    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    show rice with dissolve
    menu: 
        "Sophia's dish is simple but warm—not restaurant-level, but perfectly balanced and comforting with rice."
        "You raise your empty bowl.":
            "Sopphia comes and help yo collect a new bowl of rice."
        "\"…One more, please.\"":
            s hap"I'm glad you like it. I can cook for you again next time."
    
    show sop
    with dissolve

    show pot with dissolve
    hide rice with dissolve
    "Next comes Philo's soup."
    "Sophia opens the lid—"

    show soup with dissolve
    hide pot with dissolve
    "…Isn't borscht supposed to be red?"
    "The soup is a bizarre murky brown. Something unidentifiable floats on top."
    s bad "Uh-oh."
    "In a world without doctors, you absolutely cannot risk food poisoning."
    "Everyone slowly closes the lid."

    hide soup with dissolve
    stop philo fadeout 1.0

    "Gain topics: {b}The Borscht Disaster{/b} and {b}Sophia's Cooking skill{/b}"
    h "Hehe, those are conversation topics! Talk to them tonight—you might learn something useful!"
    h "Good luck!"
    jump d1a
    return

#kitchen call 1:help sophia
label help_philo:

    hide sop
    with dissolve
    show phi:
        xpos 960
    with dissolve

    h "Hehe, you get a conversation topics related with Philo here!"
    h "Talk to her tonight—you might learn something useful! Good luck, girl!"

    p smi "Thank youuu~!"

    "She flashes you a heart gesture, then leans closer."

    p fun "(whisper) Honestly… this is my first time making this dish. So I'm really happy you chose me!"
    "You're not even sure if you can cook at all, but now that you've chosen her, you might as well commit."

    "You chop vegetables, caramelize onions, stir-fry tomatoes until they bleed red, and add celery."

    "Meanwhile, Philo carefully follows the recipe and pours beef broth and beef cubes into the pot."

    "So far so good."

    p smi "High-five!"

    menu:
        "High-five!":
            "You slap her palm. The sound is oddly loud in the empty kitchen."
            p smi "Nice! Teamwork!"
        "Thumbs up!":
            "You just give her a thumbs up instead."
            p smi "Hehe, I'll take that as a yes."

    "You finish adding the vegetables. Philo adds spices, bay leaves, and beets into the pot."
    
    return

#kitchen call 2: help Sophia
label help_sophia:

    hide phi
    with dissolve
    show sop:
        xpos 960
    with dissolve

    h "Hehe, you get a conversation topics related with Philo here!"
    h "Talk to her tonight—you might learn something useful! Good luck, girl!"

    "Sophia seems slightly surprised you picked her, but she smiles softly and nods."
    "She explains the seasonings and proportions. Before you know it, she's already chopped every ingredient with graceful precision."
    "You hand her the spices; she tosses in the base, adds the ingredients, controls the heat, and seasons the dish in one smooth motion."
    "You quietly cook rice and serve it."
    
    return

#day 1 afternoon, dicide where to go
label d1a:  
    
    play music bgm fadeout 1.0 fadein 1.0

    $e_1 = 1
    p nor "Ahh, I'm full! Where should we go next?"
    s nor "I want to check the library. There might be internet access there, or at least more clues about the current state of the world."
    p nor "I'm in! I actually wanted to check the library for cookbooks anyway!"
    p fun "Or... the music room sounds super fun too~ Hehe, my intuition tells me we'll find a surprise there~"
    h "Oh—so they're planning to explore? Well, just pick a spot! Who knows, it might actually help you understand this world."

    menu:
        "what do you want to do?" 
        "\"library\"" if rm_lib == 1 and e_1 == 1:
            $rm_lib = 0
            $e_1 = 0
            call library from _call_library
        "\"music classroom\"" if rm_mus == 1 and e_1 == 1:
            $rm_mus = 0
            $e_1 = 0
            call music from _call_music
    
    stop bgm fadeout 1.0
    
    jump d1n 
    return

#decide to go to library
label library:
    scene library
    with fade

    show phi:
        xpos 500
    with dissolve

    show sop:
        xpos 1960 - 500
    with dissolve

    #philo show up
    p fun"Yesss, cookbooks!"
    "You follow her into the school library."
    "The shelves are old and dusty, but there are more books left than you expected."

    #sophia show up at back
    "Philo dashes straight toward the cooking section, while Sophia quietly browses the science shelves."
    
    menu:
        "find Sophia":
            $f_s += 1
            $tp_ls += 1
            call lib_s from _call_lib_s
        "find Philo":
            $f_p += 1
            $tp_lp += 1
            call lib_p from _call_lib_p           

    return

#library: decide to find sophia
label lib_p:

    hide sop
    with dissolve

    show phi:
        xpos 960
    with dissolve

    "You find Philo hugging a whole stack of brightly colored cookbooks, stuffing them into her arms like she's raiding a clearance sale."
    p fun "Look! I found so many!"

    show cookbook with dissolve
    "You found the book titles are: {i}How to Please Your Stomach, Soup You Can Make With Nothing but Love and Salt, Win Her Heart by Winning Her Stomach First!{/i}"
    hide cookbook with dissolve
    p nor"Aren't these titles amazing?"
    "You stare at her."
    "A person whose borscht turned black earlier is somehow more enthusiastic now…?"
    h "Hmm… she likes suffering. Maybe she's just a glutton for punishment."
    "You're… pretty sure the head made that up."
    "Philo suddenly looks up, leaning close enough to interrupt your thoughts."
    #philo change expresion: oh, please!
    p akw"Do you think… there's hope for my soup?"
    menu: 
        "Her eyes sparkle like a kid waiting for a gold star. You suddenly feel bad for her."
        "\"(Gently) …Okay.\"":
            p fun"Hehe! Then I'll keep trying! I'll make the 101st soup for you~"
            "You feel a chill run down your back."
        "\"Let's…see?\"":
            p nor"Hmm… you're right. Science relies on data! Maybe I should ask Sophia for help… or test every method in these books one by one…"
            "She is already lost in thought."

    menu:
        "\"Why do you like cooking so much?\"":
            p "Hmm, why indeed?"
            "She tilted her head, looking at you."
            p "Do you like to eat?"

    menu:
        "\"Delicious food makes me happy!\"":
            pass
        "\"Because people have to eat to survive.\"":
            pass
    
    p nor "Is that what you think?"
    p akw"To me, eating is a very important part of enjoying life."
    p nor"Eating is something we do every day, but it's also one of the happiest things, isn't it?" 
    p nor"You have to eat to fill your belly, and only with a full belly do you have the strength to truly live."
    p akw"Grandpa always told me: 'Eating well means living well!' It's a privilege only we—the living—get to experience, you know?"
    "You thought of those who had turned to ash. They could no longer enjoy a meal."
    p smi"So, I want to cook the food I love! Because living is all about eating well, enjoying your favorite foods, and making yourself happy!"
    "You looked at the girl. Her eyes were sparkling—a look that only appears when someone talks about the things they truly love."
    p nor"Let's go! We should go find Sophia. Time for the next location?"
    p smi"Thank you for keeping me company~"

    "Gain topics: {b}Cook! Cook! Cook!{/b}" 
    return

#library: decide to find philo
label lib_s:

    hide phi
    with dissolve
    show sop:
        xpos 960
    with dissolve

    "Sophia is standing in the science section."
    show textbook with dissolve
    "You find she is reading a thick book: {i}The Order of Time{/i}"
    hide textbook with dissolve
    "Her calm expression makes her look like she could file the entire world into neat folders."
    "You walk closer."

    s nor"Are you here to ask me about the materials? I just reconfirmed the information online."
    s nor"Unfortunately, all major online forums and social media platforms are dead."
    s nor"The 'Ashen Event' three days before the disaster acts as a cutoff point."
    s nor"That was the day people started turning into ash one after another, so there are no new posts from anyone at all."
    s nor"I was wondering if there might be other survivors, so I checked basically all the social platforms—Facebook, X... hoping to find some traces of living people."
    s sad"Unfortunately, there was nothing."
    "Sophia sighed."
    s nor"Forget it. Oh right, what kind of books do you like?"
    "Sophia realized something, and shook her head."
    s sad"Ah, right, I forgot you lost your memory."
    s nor"What's about this?"
    "Sophia smiles softly and lifts the book."

    s nor"DO you like these kinds of books, too?"
    menu:
        "\"Sure!\"":
            "No matter what, you don't want her to feel sorry. "
        "\"Emm...\"":
            "When you see the thick book, your feel dizzing with no reason."
    "Sophia smiles softly and lifts the book."
    s nor"I've always been fascinated by natural science. I enjoy the feeling of using it to decipher the world."
    s nor"I want to understand the laws that govern all things. Understanding them gives me a sense of confidence and security that nothing else can."
    #sophia, sad expression
    s sad"But now... that very knowledge... sometimes makes me feel utterly powerless." 
    s sad"The physics I know, the laws I trusted—they used to explain everything. Yet now, new things keep appearing that defy those rules." 
    s sad"I can't understand them. And because I can't understand them... I can't do anything." 
    s sad"I'm forced to stand by and watch... as everything slowly falls apart."
    "She looks briefly embarrassed."
    s nor"Sorry… I shouldn't dump this on you."
    menu:
        "\"That knowledge still matters.\"":
            s hap"…Maybe. Thank you for saying that."
        "\"Unknown things mean you can understand new things from the beginning.\"" :
            #sophia smile
            "Sophia blinks in surprise, then smiles softly."
            s hap"…I'll try to believe you."
            "You feel her walls lighten—just a little."
    "Gain topics: {b}Sophia & Natural Science{/b}" 

    p "How did your search go?" 
    "Philo's voice came from the distance."
    s nor "It seems Philo is done on her end too. We should head to the next location."

    return

#decide to go to music classroom
label music:
    scene music
    with fade

    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    $f_p += 1
    $tp_ms += 1
    $tp_mp += 1
    $rm_gym += 1
    "You push open the music room door. Inside sits an old, dust-covered piano."
    p fun"Whoa— a piano! Can I try it?"
    menu:
        "\"Let's see what you've got?\"":
            p akw "Even if I couldn't, I'd fake it till I make it!"
            "She pauses."
        "\"…You can play?\"":
            p akw "…Okay, I actually can't play. But I'm brave enough to try!"

    #Philo go back
    "She presses a single key."
    "Ding—"
    "The sound spreads through the empty room."
    "Then she looks at you, surprisingly serious."
    p nor "You know… when I was little, my grandpa brought me to an impress concert. A super weird one."
    "She mimics a pianist opening the lid."
    p nor "The performer walked on stage. Didn't play a single note. He only—"
    #change expressions, you know...
    p fun"Clack."
    p nor"Opened the lid."
    p fun"Snap."
    p nor"Closed it."
    p fun"The 'music' was the audience breathing, coughing, chairs shifting. They are all ordinary sound, but every time the lid opened,the world created something completely unpredictable."
    p smi"Every performance was unique. Isn't that kind of amazing?"
    #philo smile
    "As she speaks, she slowly lifts the piano lid."
    "Clack."
    "The air changes instantly. Dust in the sunlight shivers. Somewhere beneath the floor—"

    #Sophia change expression
    show phi sad
    with dissolve
    show sop afr
    with dissolve

    "Suddenly, Sophia's expression hardens."
    show asher with dissolve
    "A moment later, a massive gray silhouette sways into the room."
    "Humanoid—but stretched, distorted, as if someone sculpted a man from ashes and forgot to stop."
    hide asher with dissolve
    "Sophia leaps in front of you."
    s afr"Stay back! This is an {b}Asher{/b}—the kind the reports said appeared right after the Ashen Event!"
    s afr "We don't know if it's hostile—"
    menu:
        "You decide to:"
        "Observe it carefully":
            show asher with dissolve
            "The shadow does not attack. It just… stands there."
            "Listening."
            hide asher with dissolve
        "listen what it said":
            "You hear it repeating a single broken note, over and over, like a damaged recorder."
            "Meaningless sounds shouldn't feel so heavy… yet they do."

    show phi fun
    with dissolve
    "Then—Philo suddenly blinks, as if something pulls her back to the piano."
    show phi ser
    with dissolve
    "She sits down, inhales, and plays a tiny melody—soft as breathing, gentle as rustling leaves.
    But honest. Not quite music."
    show asher with dissolve
    "The Asher freezes."
    "It seems to remember something…or wait for something."
    "Then, slowly, it retreats into the hallway and falls apart like drifting ash."
    hide asher with dissolve
    show phi nor
    with dissolve
    "Philo exhales."
    show sop bad
    with dissolve
    "Sophia puts down the weapon in her hand."
    s nor"Philo… do you know something about Asher? How did you know what to do?"
    p fun"I don't. But I'm pretty sure it came because it sensed the piano. "
    p akw"So I just… answered it?"
    #show a picture of a key
    menu:
        "Something rings near your foot."
        "pick it up":
            show key with dissolve
            "You pick up an old key."
    h "Oho—— the gym key! Congrats, you just unlocked a main story event~"
    h "…If this were a game, anyway。"
    hide key with dissolve

    "Gain topics: {b}The Shadow and Intuition{/b} and {b}Protection{/b} "
    return

#day 1 night, night talk
label d1n:
    play music night fadeout 1.0 fadein 1.0

    scene d2n
    with fade

    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    p fun "Wow, it's late already."
    s nor "Yeah, I think it's better to find somewhere to have a rest."
    p nor "Ohh, three beds? Right? Actually, when I wake up in this school, I found myself inside the health room."
    p fun "It has three beds, and I promise it's safe! Emm, from a lady's intuition!"
    menu:
        "\"Do you mean you forgot how you comes here?\"":
            pass
    p akw"Never mind!! Let's go!!!"
    "Philo leads you and Sophia toward the health room."
    "After Sophia check and make sure it's safe, you get in the room."

    scene dorm_n
    with fade

    hide phi
    with dissolve
    hide sop
    with dissolve

    "You start to select the bed, and prepare to sleep."
    h "Hey. Do you remember you get topic today? It's time to discuss with them."
    "At this time philo suddenly yell:"
    p "Night is the best time for quiet little secrets… How about we have a girls' pajama party tonight~?"
    while nt_1 == 1: 
        menu:
            "What's topic do you want to chat:"
            "The Borscht Disaster" if tp_kp == 1:
                $tp_kp = 0
                call topic_k_p from _call_topic_k_p
            "Sophia's Cooking skill" if tp_ks == 1:
                $tp_ks = 0
                call topic_k_s from _call_topic_k_s
            "The Shadow & Intuition" if tp_mp == 1:
                $tp_mp = 0
                call topic_m_p from _call_topic_m_p
            "Protection" if tp_ms == 1:
                $tp_ms = 0
                call topic_m_s from _call_topic_m_s
            "Cook! Cook! Cook!" if tp_lp == 1:
                $tp_lp = 0
                call topic_l_p from _call_topic_l_p
            "Sophia & Natural Science" if tp_ls == 1:
                $tp_ls = 0
                call topic_l_s from _call_topic_l_s
            "\"I'm tired.\"":
                $nt_1 = 0

    p "Good night, girls~"

    menu:
        "close your eye.":
            "You feel your consciousness slowly slipping away."

    scene dark
    with Fade(1.0, 0.5, 1.0)
    
    show head 
    with dissolve

    h "Not bad, kid."
    "You see that annoying head again, but you haven't realized what the heck it is."
    h "Looks like you got along well with both Sophia and Philo today. Good, good—keep that energy tomorrow."
    h "If you're asking why you should keep exploring... heh, good question."
    h "Let me ask you something first: what do you think humans are made of?"
    menu:
        "\"As everyone knows, humans are carbon-based lifeforms.\"":
            h "What kind of standard ChatGPT answer is that?"
            h "In my opinion, it's memories."
        "\"Memories. The traces of living in this world.\"":
            h "Correct. It is memories."

    h "When you interact with the world, you create memories."
    h "You can remember every flower, every leaf, the feeling of every breeze against your cheek, and every conversation you have with people."
    h "Everyone's experience is different, so their memories are different too."
    h "It is exactly these memories that make up 'you'. It is exactly because your memories are different from others that you become different people."
    h "When you woke up, you had no memories. But everything you have experienced here has built the current 'you'."
    h "And everything you experience in the future will become a part of you."
    h "So in my view... why not continue staying here with the two of them? Witness their stories, and build a brand new self."
    h "Well, you're amnesiac, stuck in a weird place."
    h "Having reliable people around is better than wandering alone, right?"
    menu:
        "\"Sounds like a pyramid scheme.\"":
            pass
        "\"I will decide.\"":
            pass
    h "Okay, okay, it depends on you. Of course, you can end it anytime, can't you?"
    h "Sweet dreams!"
    
    hide head 
    with dissolve
    "Having the reliable Sophia and the quirky Philo around is still a good thing, right?"
    "As for that head—its mouth is annoying, and it always acts like it's hiding something from you—but having all of them by your side is probably still a good thing…"
    "With that thought, you finally lost consciousness completely."
    "..."
    "......"
    "..."
    "......"

    stop night fadeout 1.0
    jump d2m
    return

#day 2 morning: 
label d2m:

    play music sophia fadeout 1.0 fadein 1.0

    scene black
    with Fade(1.0, 0.5, 1.0)

    scene dorm_m
    with fade

    "You slowly open yours eyes,letting the world come back into focus."
    "You find none around, both Sophia and Philo's bed are empty."
    "Sophia folded her blanket perfectly and set it at the end of the bed."
    "Philo, on the other hand, twisted hers into an S-shape — obviously on purpose."

    menu:
        "Wait, it's not time to think about this."
        "\"Philo---\"":
            pass 
        "\"Sophia---\"":
            pass
    "No one reply."
    "Your mind begins racing."
    "When the amnesiac you first woke up, the two girls were already by your side. You didn't trust them that much at the beginning, but they felt… almost like friends."
    "If you were to lose them, what would happen to you?"
    "Left alone in a world where everyone has turned to ash?"
    "How would you survive?"
    "What are you supposed to do?"
    "And even if you could survive—why keep living at all?"
    "In other words, in this world where you've forgotten who you are and lost everything from your past… what meaning is there in staying alive?"
    "You've never once thought about this question before."
    "Suddenly, you feel something staring at you from the doorway."
    "Your body stiffens, and you can only turn your head slowly."
    u "Aaaooo!"
    menu:
        "A dark figure leaps inside! Quickly!"
        "Philo, I know it's you.":
            p "Come on, just cooperate with me a little…"  
        "Aaaaah!":
            p "Ahhh! I'm so sorry—I didn't think I'd really scare you! Are you okay?"

    stop sophia
    play music philo fadeout 1.0 fadein 1.0

    show phi
    with dissolve

    "It's barely morning and Philo is already fooling around, but somehow, the sight of her fills you with relief."
    "At the very least… you're not alone."
    p akw"Sophia and I saw you weren't waking up, so we went to grab breakfast first."
    p fun"Now since that you're up, come to the kitchen, okay? Chef Sophia already whipped up something yummy~"
    menu:
        "\"okay.\"":
            "You nod, get yourself ready, and head toward the kitchen."

    scene kitchen
    with fade

    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    $e_2 = 2

    stop philo fadeout 1.0
    play music bgm fadeout 1.0 fadein 1.0

    "When you reach the kitchen, Sophia is waiting there."
    "You say \"thank you\" to her and have your breakfast."
    "It's glad she is there, and she is willing to prepare breakfast for you."
    
    menu:
        "After you finished the breakfast, it's time for you to decide where to explore today."
        "\"library\"" if rm_lib == 1 and e_2 >= 1:
            $rm_lib = 0
            $e_2 -= 1
            call library from _call_library_1
        "\"music classroom\"" if rm_mus == 1 and e_2 >= 1:
            $rm_mus = 0
            $e_2 -= 1
            call music from _call_music_1
        "\"gym\"" if rm_gym == 1 and e_2 >= 1:
            $rm_gym = 0
            $e_2 -= 1
            call gym from _call_gym

    scene kitchen
    with fade

    play music bgm fadeout 1.0 fadein 1.0

    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    "After exploration, you decide to cook. You accept a cook book from Philo, and tried your best."
    "Luckily, both Pholo and Sophia like your meal."
    "After lunch, you rest for a while."
    p nor"It's afternoon, where do you want to explore?"

    menu:
        "It's time to explore:"
        "\"library\"" if rm_lib == 1:
            $rm_lib = 0
            call library from _call_library_2
        "\"music classroom\"" if rm_mus == 1:
            $rm_mus = 0
            call music from _call_music_2
        "\"gym\"" if rm_gym == 1:
            $rm_gym = 0
            call gym from _call_gym_1
    
    stop bgm fadeout 1.0
    jump d2n

    return

#explore gym
label gym:
    
    stop bgm fadeout 1.0
    play music sophia fadeout 1.0 fadein 1.0

    scene gym
    with fade

    show phi ser:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    $f_s += 1

    "With the key from the music room, you head toward the abandoned gym."
    "The iron door, bleached pale by the sun, lets out a cold breath as you push it open."
    "Silence."
    "Not the quiet of an empty room, but a heavy stillness that feels like the air has stopped moving."
    "Even Philo, who normally chatters nonstop, goes silent at the doorway."
    "She silently gaze at a direction."
    "You follow her gaze."
    "In the center of the court stand several gray figures."
    "Not quite statues, not quite people—just shapes caught between both."
    #sophia, serious
    p fun "(whispering)Wow… a whole bunch of big… gray… uh, things. This looks worse than my borscht disaster, right?"
    show sop sad
    with dissolve
    menu:
        "Sophia gives you a look."
        "Go check with Sophia.":
            show sop hap
            with dissolve
            "She gives you a small smile, her lips shaping a soft:"
            s hap"(silent)Thank you."
    "Before you can move, the gray figures suddenly crackle:"
    u "……krk……p—zzt……la……"
    "A cold shiver runs down your spine."
    "That sound—is exactly what the Asher in the music room made!"
    "Sophia inhales slowly."
    s nor"Hello…?"
    "Silence. The Asher don't reply."
    show ashers with dissolve
    "Sophia watches them for a moment longer, her mind already piecing things together."
    menu:
        s sad"...They don't seem alive. But some of them look… familiar."
        "\"That one holding the kite—Benjamin Franklin? \" ":
            pass
        " \"The noisy-looking one—Mark Twain?\"":
            pass
    hide ashers with dissolve 
    p ser"So can we understand that these Asher are those who passed away?"
    "Then she lowers her gaze."
    p sad"…But my grandpa isn't here."
    p sad"I hope he can stay with me though he might become Asher."
    menu:
        "You gently patted her shoulder to comfort her. Then, you decided to voice the conclusion for her."
        "\"These aren't people who died naturally. They're the ones taken by The Ashfall Event.\"":
            pass

    #Sophia change expresson
    show sop ama
    with dissolve
    "Sophia falls silent—too silent."
    "Then she freezes."
    "Your eyes follow her stare."
    show family with dissolve
    "In the corner stand three smaller gray figures, leaning gently into each other."
    "Their postures familiar in a way that hurts."
    "Sophia steps toward them, each step like walking into a storm."
    "She reaches out her hand—then pulls it back sharply, as if a touch might make them crumble."
    hide family with dissolve
    s afr"(trembling)… This height… this silhouette … No… impossible…"
    "The Sophia who usually remains calm through everything is trembling so hard her shadow shakes on the floor."
    s afr"Why…Why are they here…Why am I the only one left…?"
    "Her breath turns uneven, like she's drowning in the air."
    "You realized that these grey looks like a family: a father, a mother and a little girl. She must be Sophia's sister."
    "Philo tries to approach, but she stops in the middle of the road"
    menu:
        "You step in front of Sophia gently."
        "Pat her shoulder":
            pass
        "\"We'll figure this out together.\"":
            pass
    show sop ama
    with dissolve
    "Sophia looks up."
    show sop afr
    with dissolve
    "Her eyes are still shaking, but slowly—slowly—they focus."
    show sop bad
    with dissolve
    "She breathes twice, steadying herself by force."
    s sad"…Thank you. I won't run from this."
    s sad"Whatever these Ashers are…I will find out."
    "She stands straight again—calm, determined."
    "But you can tell--this calm is a thin layer of frost. It will melt with the slightest warmth, and everything beneath it will come pouring out."

    stop sophia fadeout 1.0

    return 

label d2n:

    play music night fadeout 1.0 fadein 1.0

    scene d2n
    with fade

    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    "After explore two sites, you three head to the health room to sleep."
    "You see horrible things today, even Sophia, who is usually calm and dependable, was starting to fall apart."
    "You don't know what's will happen tomorrow."

    scene dorm_n
    with fade

    hide phi
    with dissolve
    hide sop
    with dissolve

    "Though the situation is bad, you decide to at least have a good sleep tonight."
    "After you lay on the bed, you heard that familiar, chirpy little-bird-like voice--"
    p "'girls' pajama party tonight~?"
    s "(sign, then smile)Off couse."


    while nt_2 == 1: 
        menu:
            "What's topic do you want to chat:"
            "The Borscht Disaster" if tp_kp == 1:
                $tp_kp = 0
                call topic_k_p from _call_topic_k_p_1
            "Sophia's Cooking skill" if tp_ks == 1:
                $tp_ks = 0
                call topic_k_s from _call_topic_k_s_1
            "The Shadow & Intuition" if tp_mp == 1:
                $tp_mp = 0
                call topic_m_p from _call_topic_m_p_1
            "Protection" if tp_ms == 1:
                $tp_ms = 0
                call topic_m_s from _call_topic_m_s_1
            "Cook! Cook! Cook!" if tp_lp == 1:
                $tp_lp = 0
                call topic_l_p from _call_topic_l_p_1
            "Sophia & Natural Science" if tp_ls == 1:
                $tp_ls = 0
                call topic_l_s from _call_topic_l_s_1
            "\"I'm tired.\"":
                $nt_2 = 0

    s "Good night. We have things to do tomorrow."
    "Sophia smile at you, you can see a new firmness in her eyes—she looks as though she's finally made her decision."

    menu:
        "close your eye.":
            "You feel your consciousness slowly slipping away, again."

    scene dark 
    with fade 
    
    show head 
    with dissolve

    h "So-so-so—how was today? Met a bunch of creepy Ashers, huh?"
    h "Scary? Confusing? Traumatizing in a fun way?"
    h "At least now you know where they come from…and you understand Sophia and Philo better."
    h "Oh, and—tomorrow is a big decision day."
    h "If this were a dating sim, it'd be the classic 'Pick one girl' choice."
    h "Hehehe."

    hide head 
    with dissolve
    "You're too tired to even complain about him. Too much has happened today, and you drift into sleep soon after."
    "..."
    "......"
    "..."
    "......"

    stop night fadeout 1.0

    jump d3m
    return 

#day 3 morning, check favor and decide character 
label d3m:
    play music bgm fadeout 1.0 fadein 1.0

    scene dorm_m
    with fade

    "You wake up slowly."

    show sop
    with dissolve

    "You look around, find Philo disappear but her blanket turns 'M' shape this times."
    "Sophia have prepared herself to cook, and she noticed you wake up."
    s nor"Good morning."
    menu:
        "\"Good morning, Sophia.\"":
            pass
    s nor"After you are ready, we can head to the kitchen togather."
    s hap"..and I have something to told you."

    scene kitchen
    with fade

    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    "After you head to othe kitchen, you find Philo waiting there~"
    p nor"See, this is my confident master pieces!"
    "She holds out a steaming bowl of soup like she's presenting a legendary treasure."
    "The color is still… unusual."
    "But the taste—It's shockingly good."
    "Perfect sweet-and-sour balance, warm, cozy, almost glowing with flavor."
    menu:
        "\"…Philo, this is… actually really good.\"":
            pass
    "Philo blinks, stunned—then practically lights up from head to toe."
    p fun"RIGHT?! RIGHT?? This is the result of {i}ages{/i} of research! I knew something good would happen~"
    p fun "And besides, good things always come in threes."
    p smi"Sooo… do you maybe want to… go somewhere with me later?"
    "You smiled. Sure enough, only Philo would invite someone in such a clumsy way."
    "Meanwhile, You're about to answer when Sophia clears her throat softly."
    s sad"I was planning to invite you as well. I'm going to follow up on some research leads…"
    s shy"If you're willing, I'd like you to come with me."
    "Philo stares at Sophia, horrified."
    p fun"W-w-wait! Sophia, are you tryting to steal her from my invitations?! I'm the lucky dog today!!"
    p akw"Emm, I'm just kiddinig! I mean—that's totally fine if you want to invite her!!"
    s sad"No worry, Philo…I'm not angry."
    s nor"I just think… there are some things that matter more if she's there."

    if f_p >= 3 and f_s >= 3:
        menu:
            "\"Um… actually… \"":
                pass
        menu:
            "\"I'd like to spend time with both of you today.\"":
                pass
        menu:
            "\"If you're okay with it…maybe we could… split the day?\"":
                pass
            "\"maybe we could… split the day? I go with one person in the morning, and the other in the afternoon.\"":
                pass
        menu:
            "\"That way… no one's left out.\"":
                pass
        "Philo blinks rapidly, and then she suddenly nods so hard she looks like a puppy hearing a snack bag crinkle."
        p fun"EHH—?! You mean—you'll come with me AND with Sophia?! That's like… double the lucky!! I—I totally agree!!"
        "She gets so excited she almost drops her spoon."
        "Sophia also lifts her head—with the faintest, gentlest smile."
        s hap"…If that's what you want, then I have no objections."
        "Philo quickly jumps in—not to fight, but to confirm, practically glowing:"
        p smi"Then let's do half and half! Morning, afternoon, whatever you want! I can totally work with that!"
        "Philo pull your hand, it looks like she couldn't wait another second before dragging you along."
        s bad"…But at least let her finish breakfast first."
        "You can't help laughing."
        h "Ohoho—look at you! Someone's getting pretty popular~Those two girls were practically \"competing\" over you, huh? "
        menu:
            "Shut up.":
                pass
            "Don't make it sound weird.":
                pass
        h "Heh heh, saying no with your mouth but smiling in your heart—"
    elif f_p >= 3 and f_s < 3:
        "Sophia's expression shifts—like she was about to say something important, but quietly folds it away."
        s sad"…I originally meant to ask if you could help me confirm something. But… on second thought…"
        s bad"perhaps I shouldn't trouble you."
        "She lowers her gaze as she organizes a stack of notes, her composure settling back in place like a practiced mask."
        s nor"It's alright. You're free to go wherever you want today. I have a few things I can handle on my own."
        "She gave you a small smile. It was the same expression she had back in the gym when you comforted her—a thin layer of ice seeming to glaze over her face."
    elif f_p < 3 and f_s >= 3:
        "Philo rubs the back of her neck, voice trailing off."
        p sad"Uh—hehe…I was gonna take you somewhere today, y'know? But… maybe I shouldn't."
        p akw"I mean, I kinda caused trouble on the first day we meet, didn't I? So today I'll just be your cute kitchen mascot!"
        p nor"You go do whatever you wanna do—I won't get in the way~"
        "She laughs like it's no big deal, but you can feel she swallowed the real words before they came out."

    $e_3 = 2
    menu:
        "decide who to talk with:"
        "hang out with philo" if f_p >= 3 and rk_p == 0 and e_3 >= 1:
                call sp_phi from _call_sp_phi
        "hang out with sophia" if f_s >= 3 and rk_s == 0 and e_3 >= 1:
                call sp_sop from _call_sp_sop

    "you still have sometime to explore:"
    menu:
        "decide who to talk with:"
        "find philo" if f_p >= 3 and rk_p == 0 and e_3 >= 1:
                call sp_phi from _call_sp_phi_1
        "find sophia" if f_s >= 3 and rk_s == 0 and e_3 >= 1:
                call sp_sop from _call_sp_sop_1
        "explore by yourself" if rk_p == 1 or rk_s == 1:
                pass

    stop bgm

    jump night_4_fork
    return

#special event of Philo
label sp_sop:
    
    play music sophia fadeout 1.0 fadein 1.0

    scene lab
    with fade

    show sop
    with dissolve

    $rk_s = 1

    "You get to the first floor of the building, and find a door with label: LAB."
    "Cracks spread across the glass like frozen flowers. "
    "When Sophia pushes the door open, her fingers tremble—not from fear, but something tighter, more familiar."
    s "...It should still work."
    "The lab is cleaner than expected."
    "Sophia moves quickly—so quickly it feels like she has done all this a hundred times before."
    "You watch her pull out glass slides, tweezers, and notes from drawers."
    menu:
        "\"Sophia… you seem a little anxious today.\"":
            pass
    "She pauses for half a second, then keeps arranging equipment."
    s nor"Because I need to confirm something."
    "She places the small fragment of a Asher—the one you found in the gym—under the microscope."
    "You found a thin beam of light reveals layers of fine, dune-like fibers."
    "Sophia stares at them with a focus you have never seen—a fragile kind of silence,as if one call of her name would make her break apart."
    s sad"My little sister…She loved biology. She used to steal my microscope and say she wanted to see if leaves had their own mini-universes."
    "Her voice is so soft it almost dissolves into the air."
    menu:
        "\"You miss her… don't you?\"":
            pass
    show sop bad
    with dissolve
    "Sophia closes her eyes and breathes deeply."
    s nor"It's not missing. I just… still can't believe she's really gone."
    "The fibers under the microscope glimmer faintly—as if breathing."
    s nor"I keep thinking…since we know now that these Ashers are composed of the ash left behind by the deceased."
    s nor"So... how do we classify them?"
    s nor"Are they biological organisms? Are they inorganic matter? Or are they... some form of wave? Or particles?"
    s sad "I know my family is right here. But they have become... this."
    s sad "A form I am completely powerless to comprehend."
    s nor "I must figure out what they are."
    s shy "Only when I understand {i}what{/i} they are... will I know how to exist alongside them again."
    "Her voice wavers— not from sadness, but from the terror of losing the possibility that they're not entirely gone."

    h "Oh, I get it now." 
    h "So basically, what she means is—she thinks that only by understanding her family's 'new form,' by figuring out exactly what those Ashers {i}are{/i}..."
    h "Can she prove that her family is still by her side? Just... accompanying her in a different way, right?"
    "The Head made a valid point."
    "You looked at Sophia's trembling shoulders and finally understood."
    "Her persistence wasn't born from a refusal to accept reality."
    "It was her only way of keeping her family 'alive' in her world."
    s bad"I can find the evidence. I definitely can. I can prove that they still 'exist'. "

    "So... how do we classify them?"
    "Are they biological organisms? Are they inorganic matter? Or are they... some form of wave? Or particles?"
    "She turns toward you, showing you her vulnerability without any disguise for the first time."
    s shy"Will you… help me confirm it?"
    menu:
        "nod":
            pass
        "\"Let's me condiser about it.\"":
            pass
    s nor"It's okay. I'm always welcome if you are willing to."
    "You decide to stay here with her at least right now."
    "The next hour feels like real research work: collecting samples, recording data, comparing structures,and discussing every tiny detail."
    "Before you leave, she speaks softly:"
    s hap"...Thank you for coming.I know this must be boring to most people."
    menu:
        "\"It wasn't boring. I know how much this means to you.\"":
            pass
    #change expression
    "Sophia blinks, surprised—then smiles, gently."
    s hap"Thank you, I'm so happy I can have you here."

    stop sophia fadeout 1.0
    return

#special event of Sophia
label sp_phi:
    
    play music philo fadeout 1.0 fadein 1.0

    scene artroom
    with fade

    show phi
    with dissolve 

    $rk_p = 1
    "The door to the art building is bent out of shape, barely hanging on by a rusty lock."
    "Philo lifts her foot—"
    "BANG!!!"
    "The door swings open."
    p fun"Ta-da! The door to art… opens just for you~~"
    menu:
        "\"…Pretty sure you just kicked it open.\"":
            pass
    "The art room is covered in dust. Old canvases lean against the walls;faded paint stains look like the leftover breath of past students."
    "Philo rushes to a cabinet and digs through it like a treasure hunter—broken crayons, half-dried paint, crumpled sketch paper."
    p nor"Great! You sit here. You'll be my model!"
    menu:
        "\"…Why paint me?\"":
            pass
    p fun"Because drawing helps people recover memories! My grandpa, the greatest art teacher in the world, said that once!'Images can wake up the deep mind'—"
    p smi"So maybe if you see your portrait, you'll remember something!"
    "She sounds so serious that you can't tell if she made it up."
    "Philo sits, rests her chin on her hands, and stares at you like she's studying a rare creature."
    menu:
        "\"You staring like that… kinda makes me shy.\"":
            pass
    p fun"It's okay~ You're shy, I'm not. That balances out!"
    "She draws a few strokes, looks at you; draws a few strokes, looks again."
    "Every glance feels like the first time she's seeing you."
    "Then she suddenly stops."
    p akw"Hey…Do you have anyone... special? You know, the kind of person you'd give your life to protect?"
    "Her voice is soft, like she's afraid to wake the air."
    "You can't answer."
    "She smiles gently."
    p akw"It's okay if you don't remember. I was just curious."
    menu:
        "\"What about you?\"":
            pass
    "She freezes."
    "The crayon slips from her fingers."
    "Slowly, she hugs her knees."
    p sad"I was in poor health when I was little, so I couldn't go to school. I was always with my Grandpa, but you know, he passed away."

    p sad"Later I was sent to high school. Everyone felt so strange to me."
    p sad "They gathered in groups of twos and threes. I didn't know anyone, and I didn't know what my classmates were talking about. Celebrities, popular brands..."
    p sad "I didn't know any of it. I had never been exposed to those things."
    p akw"But I still couldn't do it. Everyone was very friendly, but I still felt the deep difference between us."
    p akw "We just weren't the same kind of people, so I felt like a freak who didn't fit in with anyone."
    "She forces out a small laugh."
    p ser"I tried to fit in. I tried to change. But no matter what,I was always the 'perfect amount' of weird."
    "She hides her face in her knees."
    p akw"So I gave up. I think, I probably can just be myself."
    "For the first time, she looks vulnerable."
    menu:
        "\"Philo… you're not weird\"":
            pass
        "\"You're just… special.\"":
            pass
    "She jerks her head up."
    p sad"Special! … Is that a good thing or a bad thing?"
    menu:
        "\"A kind of special I really like.\"":
            pass
        "\" I love spending time with you.\"":
            pass
    "Philo skipped and twirled around, her skirt flaring out like a blooming flower."
    p smi"Then I've decided!!! I'm painting you ten times more beautiful than real life!!"
    "Your floating Head mutters."
    h "Alright, alright! Draw me—ah, wait, draw you—and make it gorgeous!"
    "You ignores it. Philo drags you to the best patch of sunlight."
    p nor"Grandpa said artists shouldn't just draw what they see…but what they feel."
    menu:
        "\"Then what do you feel about me?\"":
            pass
    "Still drawing, she answers:"
    p smi"Hmm…Like someone who hears all my weird thoughts, and doesn't run away. A very warm color."
    "Your heart stutters a bit."
    "On the paper, your lines look soft—like a shape she finally dares to lean on."
    "She claps her hands."
    p fun"Done! If you ever get your memory back, you must tell me the first thing you remember!"
    menu:
        "\"Okay.\"":
            pass
    menu:
        "\"But you also have to tell me—what kind of grandpa teaches that kind of art style?\"":
            pass
    "Philo laughs until she bends over."
    p smi"He was the greatest weirdo in the world—and the gentlest one."

    stop philo fadeout 1.0

    return

#topics!! we have 6 discussion topics
label topic_k_p:
    $f_p += 1
    p "So can anyone tell me… why did my borscht turn black?!"
    s "Technically, that shouldn't happen. Borscht doesn't really burn that easily."
    p "Right?! I followed the recipe and added only a small amount of bay leaves…"
    menu:
        "\"…Define 'small'.\"":
            pass
    p "Well… around the same amount as the cabbage on top? "
    p "They're both leaves, so I figured the portions should be similar."
    s "...So that's why the jar is empty now."
    s "Philo, I have to say, bay leaves is a seasoning, so you shouldn't put that much. You used the whole pack on one dash."
    "She sighs deeply."

    return

label topic_k_s:
    $f_s += 1
    p "Sophia, I really want to learn from you. How do you make everything taste good?!"
    s "I learned from my family. We ran a small restaurant, and I helped often."
    menu:
        "\"Oh—so you're basically the apprentice of a master chef?\"":
            pass
    p "(clapping)Master chef apprentice!! Cheers!"
    s "(flustered)Don't tease me…I helped because both my parents worked."
    s "Sometimes Dad had to take care of my sister, so when no one could manage the restaurant, the responsibility fell to me."
    menu:
        "\"That must have been so much—studying, helping your family, running a business…\"":
            pass
    s "For my family, it was worth it."

    return

label topic_l_p:
    $f_p += 1
    menu:
        "\"Philo, you keep trying even after failing miserably.\"":
            pass

    menu:
        "\"Are you… a masochist?\"":
            pass

    s "(spits out water)pfft!"
    p "Why does liking challenges make me a masochist?!"
    menu:
        "\"Well, most people are scared of messing up. They like keeping control—classic sadist behavior.\"":
            pass
    p "(thinking seriously)So… being a masochist depends on whether you can handle failure…?"
    s "These two topics should not connect at all!"
    "She sighs."
    p "But maybe Philo just enjoys trying new things. Whether it succeeds or fails."
    menu:
        "\"Maybe\"":
            pass

    return

label topic_l_s:
    $f_s += 1
    p "Sophia, today in the library, I found you thick science books. You really loved stuff like… electricity experiments with kites?"
    s "Yes, but why you use Flanklin as an example? Physics was interesting to me."
    menu:
        "\"How so?\"":
            pass
    s "When I learn how the world works, it feels like…everything becomes..."
    s "understandable. Predictable. Something I can grasp."
    p "Wow. Terrifying sadist energy."
    s "…Huh?"
    menu:
        "\"But science also has another benefit, right?\"":
            pass
    s "Mm. It help be becoming an engineer. It pays well. I wanted to make life easier for my parents, and I wanted my sister to buy things she liked."
    menu:
        "\"That's practical… but understandable.\"":
            pass
    s "(smiling softly)It sounds utilitarian, I know."
    s "But once I realized I could use physics to understand my own life…it became meaningful in a new way."
    p "So the meaning is: explain everything with science? And if science can't explain it, invent a new theory?"
    p "...that's one way to put it in."
    p "So you do want to control everything!! Total sadist!"
    s "Hey—!"
    return

label topic_m_p:
    $f_p += 1
    s "Philo, earlier when you played the piano… was it really just intuition?"
    p "Pretty much! It felt like—'Yep, press this key right now!'"
    "You stare at her suspiciously."
    p "Don't look at me like that! I was serious!"
    "She rubs her fingers."
    p "But… that Asher felt familiar. My grandpa used to hum that rhythm. I just… followed it."
    "She gives a guilty smile."
    p "No idea why the Asher walked away though."
    s "Possibly your music was so avant-garde that a conservative Asher simply couldn't handle it."
    menu:
        "\"So it ran away in fear?\"":
            pass
    p "HEY!"
    p "HEY! If it creeps into your room tonight, that's on you two!"

    return

label topic_m_s:
    $f_s += 1
    menu:
        "\"When you stepped in front of us earlier… weren't you scared?\"":
            pass
    "Sophia pauses."
    s "Of course I was scared. But you two were behind me. So I had to take a step forward."
    "Philo pops her head out of her blanket."
    p "Sophia was SO cool!"
    s "I wasn't."
    "She folds the edge of her blanket with her fingers."
    s "I just… don't want anyone else to disappear."
    "The air grows soft, quiet."
    menu:
        "\"Thank you.\"":
            pass
    "Sophia lifts her gaze, her eyes gentler."
    s "With you two here… I feel less afraid too."

    return

# Sophia Route Start
# Night 4: The Fork in the Road
label night_4_fork:

    play music night fadeout 1.0 fadein 1.0

    # Using your defined background for Dorm Night
    scene dorm_n
    with fade

    "Night had fallen by the time you and Philo returned to the dorms."
    "Sophia was nowhere to be seen. Her bed sat empty, the sheets undisturbed."

    show phi nor
    with dissolve

    "Noticing your gaze lingering on that vacancy, Philo leaned in close."

    p nor "Aww, are you worried about Sophia?"

    "You nod silently."

    p nor "Mhm... I saw her heading toward the gymnasium earlier. She was carrying a bunch of lab equipment."
    p nor "She said... she wanted to spend some time with her family. Just to talk to them for a bit."

    # Philo's expression softens
    p akw "Don't look so anxious. She'll be alright."
    p nor "Sophia just needs a little space right now—a place that belongs only to her."

    p fun "Alright, alright! Time to rest."
    p fun "Whether you decide to go help Sophia with her experiments, or let me help you find your memories... you need to get a gooood night's sleeeep first."

    p akw "Of course... I still hope you'll pick me. I really want to help you find the pieces of who you are! And besides..."

    "She turned away, hiding her face from you."

    hide phi
    with dissolve

    p "I... I just want to be with you."

    "Her voice trailed off into a whisper. It seemed she was done talking for the night."

    "You glanced one last time at Sophia's empty bunk, then closed your eyes."

    # Using your defined solid black image for internal thoughts/sleep
    scene dark
    with dissolve

    "But sleep didn't come immediately; your thoughts drifted, tangling around the two girls."

    # --- Internal Monologue ---
    "Sophia is at the gym, keeping vigil with her family. That was her goal from the start, wasn't it? To find her sister."
    "But now that she’s finally found her... now that her sister is just an Asher... she’s spiraling."
    "The pain is messy and real. Yet, she’s forcing herself to remain rational."
    
    "And then there’s Philo. A quirky, unpredictable spark of energy."
    "Unlike Sophia, she doesn't seem to carry a heavy burden. She finds joy in simple things—good food, idle chatter."

    # --- Head Interruption ---
    show head
    with dissolve

    h "Wow. Look at you, thinking all on your own. I'm impressed."
    h "Anyway, here's a tip: if you want to witness a story in its entirety, it's best to devote yourself wholeheartedly to one heroine."
    h "Heh. Struggling to choose? That’s life, kid. You have to let something go to hold onto something else."

    hide head
    with dissolve

    # --- The Choice ---
    menu:
        "You made your choice."

        "Stay by Sophia's side":
            "With your resolve hardened, you finally drifted into the dark waters of sleep."
            # Proceed to Morning 5 (Sophia Route)
            jump morning_5_empty_plate

        "Stay by Philo's side (Locked)":
            "You decide to stay with Philo... (To be continued in Philo Route)"
            "Since Philo's routine will is not available in this version, please play Sophia's routine first."
            jump morning_5_empty_plate

    stop night fadeout 1.0
    return

# Morning 5: The Empty Plate
label morning_5_empty_plate:

    play music bgm fadeout 1.0 fadein 1.0

    scene kitchen
    with fade

    # Show both girls side by side
    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    "You opened your eyes. Leaving the room, you navigated to the kitchen with the ease of habit."
    
    "Both girls were already there. When you announced your decision, Philo flashed you a smile, though it didn't quite reach her eyes."

    p akw "It's okay! Sophia's situation is important, after all. She definitely looks like she needs you more right now."

    "For some reason, Philo didn't seem to have much of an appetite today. She picked at her food for a moment, then stood up and quietly left the dining hall."

    # Philo leaves the room
    hide phi
    with dissolve
    
    # Re-center Sophia
    show sop bad:
        xpos 960
    with dissolve

    # Focus shifts to Sophia
    "You turned your gaze to Sophia. She, too, had barely touched her meal." 
    
    "Her attention was entirely consumed by the documents spread out before her. Leaning in closer, you noticed the dark circles under her eyes had grown heavier since yesterday."

    "Sensing your gaze, Sophia looked up. She offered you a small, apologetic smile."

    s sad "Sorry. I was reviewing the protocols we designed yesterday."
    s sad "I just... I couldn't sit still anymore. I need to know what exactly has become of my family."
    s nor "Today, we are testing for signs of life. We need to determine if an Asher is still a living organism."
    s nor "If they are still biological, it means my family is still alive."
    s nor "It would mean the transformation just changed them into a different life form—that they simply aren't 'human' anymore."

    menu:
        "\"You really should eat first.\"":
            # Shows care for her health
            $ f_s += 1
            pass

        "\"Are you holding up okay?\"":
            # Shows care for her mental state
            $ f_s += 1
            pass

    s hap "I'm fine, really. I always get a bit too... intense when I dive into experiments. Thank you for worrying about me."

    "Still, she finally set the documents aside, picked up her utensils, and began to eat breakfast with you."

    jump sophia_lab_verdict
    return

# Evening 5: The Lab: A Silent Verdict
label sophia_lab_verdict:

    scene lab
    with fade

    show sop nor
    with dissolve

    "After breakfast, you returned to the laboratory together." 
    "The lights overhead were stark white, just as they always were, yet the atmosphere felt distinctly different."

    "You watched Sophia. Her movements were as precise and efficient as ever, but you noticed the small cracks in her armor."
    "Every time she turned a page of data or picked up an instrument, she took a sharp, shallow breath. Like she was steeling herself for battle."

    "You understood. She was desperate to analyze the Asher, desperate for information—but she was terrified of finding an answer she couldn't accept."

    s nor "Alright. These are the four main experiments we need to run. Take a look."

    "She handed you her checklist, clearly annotated with pens of different colors."

    # Initialize a list to track choices. 
    default experiment_progress = []

    jump lab_experiment_loop
    return

label lab_experiment_loop:

    # If all 4 experiments are done (list length is 4), jump to conclusion
    if len(experiment_progress) == 4:
        jump lab_experiment_conclusion

    menu:
        set experiment_progress

        "Experiment 1: Microscopic Analysis":
            "Sophia placed the ash on a slide and slid it under the lens."
            
            s nor "Normal biological tissue... we should at least see cell walls or fiber structures."

            "You watched her profile. For the first time, you saw her brows knit together in confusion." 
            "You leaned in to look down the eyepiece—"

            "There was no trace of life in the ash. Just powder. Random, disordered particles. Like sand. Like dust."

            s sad "......No cellular structure."
            
            "You saw her hand slowly tighten its grip on the microscope's arm, knuckles turning white."
            
            jump lab_experiment_loop

        "Experiment 2: DNA Staining":
            "Sophia dripped the reagent onto the sample." 
            "Under normal circumstances, if there was life—even a trace of genetic material—the dye would react."

            "But now— Colorless. Completely colorless."

            s bad "......No DNA."

            "You caught a flicker of panic in the depths of her eyes, which she quickly suppressed."
            
            jump lab_experiment_loop

        "Experiment 3: Protein Detection":
            "Sophia shook the test tube. There was no agglutination, no reaction on the surface."

            menu:
                "\"Which means...?\"":
                    pass

            "Sophia fell silent for a few seconds, as if forcing the words out through a constricted throat."

            s nor "It means they... no longer possess the most basic composition required for biology."

            "Her speech slowed. Like she was swallowing a truth she didn't want to admit."

            s sad "—This isn't life."
            
            jump lab_experiment_loop

        "Experiment 4: Tactile Response / Thermal Stimulation":
            "You poked the ash carefully with tweezers." 
            "No reaction. It just crumbled slightly. No elasticity, no deformation."

            "Sophia switched the device to heating mode—"
            
            "As the hot air hit it, the ash didn't melt. It simply disintegrated into loose powder instantly." 
            "Like ice, but without the water—just scattering into nothingness."

            s bad "Why... how did it maintain a human shape?"

            "When she said that, it felt like the world skipped a beat, violating the rules she knew."
            "You could vaguely sense it— This was her first moment of true fear." 
            "Not fear of the Asher. But fear that the foundation of her world was beginning to crack."
            
            jump lab_experiment_loop

label lab_experiment_conclusion:

    # The scene continues after all 4 choices are made
    stop bgm fadeout 1.0
    play music sophia fadein 1.0 fadeout 1.0

    s sad "Microstructure, DNA, protein tests—all zero reaction. Thermal stimulation caused structural disintegration."
    s bad "The conclusion is clear—"

    "She lowered her eyes, seemingly unwilling to vocalize the result."

    s afr "Ashers are not biological organisms." 
    s afr "They are... completely dead."

    # Proceed to the next section (Interlude: Paper Memories)
    jump sophia_interlude_diary

# Interlude: Paper Memories
label sophia_interlude_diary:

    scene lab
    with fade

    show sop bad
    with dissolve

    "After logging the final results into her notebook, Sophia finally stopped moving."
    "She lifted a hand to massage the bridge of her nose—"
    "For the first time, you saw her not as a lead researcher, but simply as a twenty-year-old girl, utterly worn down by the weight she carried."
    "You approached her and gently placed a cup of warm water near her hand."
    menu: 
        "\"Drink some water... Why don't you take a break?\"":
            pass
    "Sophia looked at you, stunned for a moment. As if she wasn't used to being treated with such tenderness."
    s shy "......Thank you. You always seem to remind me to stop just when I'm about to collapse."
    "She took a sip. Her shoulders sank slightly— Finally allowing herself to release a fraction of her tension."
    "You sat side by side at the lab bench. Outside, the wind whistled through the cracks in the broken windows, a faint, mournful sound."
    "Sophia cradled the cup with both hands, staring at her reflection in the water."
    "After a long silence, she spoke."
    s sad "My sister... she was four years younger than me. A very clingy kid."
    "Her voice sounded like paper left out in the sun—soft, yet brittle."
    s sad "Before I started university, she used to chase after me every day, asking:"
    s sad "'When will you be home today, Sis?' 'Will you be tired?' 'Can we eat dinner together tonight?'"

    show sop hap
    with dissolve

    "Sophia smiled faintly. It was a smile that seemed to reflect a light from a distant memory."
    s nor "She really loved my fried rice. Even though I made it so ordinarily... She always insisted it was the 'World's Best'."
    "She paused, as if trying to grasp a picture that was becoming blurry yet remained incredibly precious."
    s nor "Back then, I found it annoying. I thought she was too clingy, too childish. But thinking about it now... she just wanted to talk to me."
    "Her finger traced the rim of the cup, searching for a warmth that wasn't there."
    s sad "If she were here now... I would hold her tight. And I’d tell her— 'Ask me as many times as you want. I don't mind.'"
    "The air grew quiet. Just as you were about to say something, Sophia shook her head."
    s sad "Sorry, I'm rambling... You must find me annoying."
    menu:
        "\"Not at all. I want to listen.\"":
            pass
    "Sophia's eyes lifted slightly, as if she had been saved, just an inch, by your words."
    s hap "Thank you. Really."
    
    # Increase affection slightly for listening
    $ f_s += 1

    "She took a deep breath, seeming to step out of the heavy emotion, if only a little."
    s nor "Alright. Let's pack up the equipment. At least we finished part of the protocol today."
    "Together, you began sorting the beakers, test papers, and gloves on the table. Her movements regained their familiar cool precision and order."
    "Just as you were about to push a box of reagents back into the cabinet— Sophia suddenly froze."
    s nor "......Wait."

    #show diary_1
    show diary with dissolve
    "Deep in the cabinet, amidst the clutter of old objects, lay a small, pale yellow notebook, slightly warped from the weight of time."
    "Sophia pulled it out with trembling care."
    "On the cover, in thin, handwritten script: {i}<Diary>{/i}"
    "Sophia's breath hitched. Her fingers shuddered involuntarily."
    #diary_1 disappear
    hide diary with dissolve
    s ama "......It's... my sister's handwriting."
    "Together, you opened the first page."
    "{i}Sis came home late again today. I think she must be really tired. I want to tell her that I really, really love her fried rice.{/i}"

    show sop sad
    with dissolve
    "Sophia covered her mouth. Her eyes grew red, brimming with tears she fought hard to hold back."
    "She laughed softly, but her shoulders were trembling violently."
    s sad "She... never told me that to my face."
    menu:
        "\"But she wrote it down. Those feelings were always there.\"":
            pass
    "Sophia looked up at you. In that moment, her gaze was like a drop of warm water falling onto shattered glass."
    "For the first time— She was no longer using \"reason\" as a shield to protect herself."
    s shy "......Thank you for helping me find this. Thank you for being here."
    "She hugged the diary gently to her chest, as if she were hugging her sister."
    "And suddenly, you understood— For her, the research on the Ashers wasn't just a scientific project." 
    "It was the only way she knew how to hold onto her sister." 
    "And today, She had finally, truly \"touched\" the trace her sister left behind."

    stop sophia fadeout 1.0
    # End of scene, proceed to Night 5
    jump night_5_note
    return

# Night 5: The Note and The Void
label night_5_note:

    play music night fadein 1.0 fadeout 1.9

    scene dorm_n
    with fade

    "With the experiments concluded, Sophia returned to the gymnasium to find her family, the Ashsers, again."
    "She insisted on speaking to her sister—to say the words she never had the chance to say while there was still time."
    "You returned to the dormitory alone."
    "Philo's bunk stood empty. It was late—too late for her not to be here."
    "A sense of unease pricked at you. Frowning, you leaned in and noticed a piece of paper resting on her pillow."
    # the note show up
    show P_note as dissolve
    "{i}\"To whoever finds this:{/i}"
    "{i}How did the experiments go? I hope everything went well!{/i}"
    "{i}By the way, while I was researching recipes today, I realized there's an ingredient we don't have here at school.{/i}"
    "{i}So, I’ve gone out to find it—an Ingredient Adventure! See you tomorrow! Hope I make it back in one piece.{/i}" 
    "{i}Good luck with your research! — Philo\"{/i}"
    #the note disappear
    hide P_note as dissolve
    "So, she went scavenging for ingredients." 
    "You clutched the note, lying back on your bed, a cold sweat breaking out on your skin."

    # Closing eyes - transition to black
    scene dark
    with dissolve
    "You closed your eyes."
    "You didn't know if the outside world was dangerous. You had never been there."   
    "What would Philo face out there? It was a world she knew; perhaps exploring it was as normal to her as exploring the school was to you."  
    "But after the Ashen Event... who could guess what the world had become?"  
    "After all, strange creatures like Ashers—no, strange {i}objects{/i} like Ashers—had already appeared."
    "After all, in a world where the living can instantly turn into piles of static ash, 'common sense' no longer applies." 
    "You fold the letter, your gaze drifting involuntarily toward the window—in the direction of the gym." 
    "Sophia is still there, speaking to an 'object' that science has already sentenced to death."

    # Internal Monologue Choice
    menu:
        "The Ashers..."

        "Proof of Death":
            "The phrase sits like a block of ice, weighing heavily in your stomach."
            "Everything that happened in the lab today—"
            "The deathly silence under the microscope, the zero reaction from chemical reagents, the dust crumbling under heat..."
            "Science doesn't lie. All the data screams the same conclusion:"
            "That is not life. That is just the residue of remains."
            "If that's the case... what exactly is Sophia facing in the gym right now?"
            "Is she pouring her heart out to a pile of inorganic matter that has no hearing, no thought, not even a soul?"
            "You close your eyes, as if you can see her silhouette standing alone in the empty arena."
            "If the Ashers are just 'evidence of death,' isn't her confession right now the cruelest form of self-torture?"
            "You feel a deep sense of powerlessness."
            "You want to pull her back with logic, tell her 'Don't be foolish';"
            "But deep down, you vaguely feel—"
            "In this world covered in ash, the boundary between 'living' and 'dead' might not be as clear-cut as it looks under a microscope."
            "Maybe there are some things that even death cannot completely take away."
            "But right now, you are still in the dark, unable to find that answer."

        "Proof of Family's Existence":
            "You repeat it silently."
            "Strangely, what this phrase brings is not coldness, but a faint yet tenacious warmth."
            "Yes, scientific conclusions say they are 'dead matter.'"
            "But..."
            "Dust should have scattered with the wind. It should be a heap of loose sand."
            "But they aren't."
            "They defy physical entropy, stubbornly maintaining the posture they had in life, holding a shape that looks as if they are 'still waiting for someone to come home.'"
            "Is that really just a coincidence?"
            "Or is it that something harder than biological cells, more enduring than DNA, has forcibly held this pile of ash together?"
            "If the Ashers are proof, then what they prove is definitely not 'death.'"
            "What they prove is—that even if the body perishes, even if it turns to dust, some things still refuse to leave."
            "You lie on the bed, staring blankly at the ceiling."
            "You suddenly realize that perhaps what Sophia is desperately trying to grasp isn't a breathing 'organism,' but this meaning of 'refusing to leave.'"
            "And you... inside this shell that has lost all memory, are you also looking for the same kind of proof?"
            "Proof that you existed, proof that you are needed, proof that you are not just a blank piece of code or memory."
            "You are still far from finding the answer."
            "But you feel something in the bottom of your heart gently settling—"
            "As long as you keep walking with her tomorrow, that answer will eventually be illuminated."

    "You were far from an answer."
    "But you felt it—as long as you kept moving forward tomorrow, a path would eventually be illuminated."
    "But for tonight... you could only drift to sleep, carrying these half-formed thoughts with you."

    stop night fadeout 1.0
    # Proceed to the next morning
    jump morning_6_pivot 
    return

# Morning 6: A Pivot in the Void
label morning_6_pivot:

    play music bgm fadein 1.0 fadeout 1.0

    scene dorm_m
    with fade

    "You opened your eyes. The air still clung to the lingering chill of dawn."

    show sop nor
    with dissolve
    "Sophia was already packed and ready." 
    "She sat with her back perfectly straight, but the tips of her hair were slightly disheveled—a telltale sign that she probably hadn't slept well."
    "Noticing you were awake, she gave a curt nod."
    s nor "Good morning. ...About yesterday's results. I’ve come to terms with them."
    "You looked up at her." 
    "Her voice remained steady, but it was a different kind of steadiness than yesterday."
    s nor "They—the Ashers—are no longer biological organisms. That is a fact I must admit."
    s nor "So, I’ve decided to pivot my research direction. Last night, I found a few... potentially applicable scientific methodologies."
    s nor "After breakfast, we’ll head to the library to continue sorting through the archives."
    "As she said this, the tight knot of tension between her brows finally loosened, just a fraction."

    # Proceed to the Library scene
    jump sophia_library_rationalize

# The Library: Rationalizing the Ghost
label sophia_library_rationalize:

    # Use your defined background
    scene library
    with fade

    show sop nor
    with dissolve

    "After breakfast, you walked with Sophia into the library." 
    "You found a spot by the window. Sunlight spilled across the desk, illuminating a stack of literature she had already printed out."
    "Sophia divided the papers into three piles and handed a portion to you." 
    "Her tone held a rare note of lightness."
    s nor "Let's start with a literature review. If our methodology is correct, we might get closer to the truth."
    "Then, the library fell silent, save for the sound of turning pages."

    # Initialize list for the menu set
    default library_progress = []

label library_reading_loop:

    if len(library_progress) == 3:
        jump library_synthesis

    menu:
        set library_progress
        
        "Read Document 1: \"Microstructure of Morphologically Stable Materials\"":
            "You spread out the first document. It wasn't about biology, but strange \"man-made materials.\"" 
            "{i}It stated: Certain materials, when subjected to pressure, cooling, or environmental shifts, will maintain their original form even after they are 'dead' (structurally failed).{/i}"
            "Sophia studied the diagram, her brow twitching slightly."
            s nor "......This isn't directly related to Ashers, but the logic holds up. Retaining shape doesn't necessarily indicate 'life'."
            "She tilted her head, thinking, then added:"
            s nor "If that's the case, then the fact that Ashers keep a human form... might not be a sign of life, but simply because their physical structure is extremely stable."
            "She looked up at you."
            s nor "I know it sounds a bit horrific, but at least... it provides a rational explanation."
            "You nodded. It was certainly easier to accept than \"monstrous creatures.\""

            jump library_reading_loop

        "Read Document 2: \"Statistical Analysis of Repetitive Vibration Patterns\"":
            "The second document discussed natural phenomena."           
            "{i}The reciprocation of ocean waves, the vibration of rock strata, the repetitive resonance of metal plates in the wind...{/i}"
            "As Sophia read, she suddenly stopped."
            s ama "......So, the sounds the Ashers make... They might not be language at all, but simply a 'vibration pattern'?"
            "When she looked up, you saw a long-lost glint of light in her eyes."
            s nor "If it's just physical vibration, it explains why their voices are so mechanical, so uniform."
            "You couldn't resist a joke."
            menu: 
                "\"So the Ashers aren't talking to us? They're just... arguing with the air?\"":
                    pass
            "Sophia let out a soft laugh."
            s sad "Compared to language, I'd rather believe they are just glitching."

            jump library_reading_loop

        "Read Document 3: \"Residual Signals Following Nervous System Collapse\"":
            "The third document was the shortest and the most abstract."           
            "{i}The conclusion was a single sentence: Before total system collapse, electrical signals will spike erratically.{/i}"
            "Sophia stared at it for a long time before setting the paper down."
            s nor "In other words... the sounds Ashers make are not memories, not language, not biological reactions." 
            s nor "They are just... 'residual static'."

            jump library_reading_loop

label library_synthesis:

    "After reviewing the rest of the literature and organizing the information, Sophia sat up straighter."
    "It was as if she had finally grasped a clear thread amidst the chaos."
    "She wrote down a new direction in her notebook. Her handwriting was calm, clean, bearing that familiar resilience."
    s nor "—So, our next step is to approach this from the perspective of 'Vibration Patterns in Non-Living Structures'."
    "Watching her regain her rhythm, the weight in your chest slowly lifted."
    "Sophia seemed to sense your relief. She looked up gently."
    s hap "......Thank you for staying with me. With you here, I... I don't get dragged away by my emotions as easily."
    "You immediately pretended to cough and quickly looked down to organize the papers."
    menu:
        "\"Since I've been doing all this grunt work... shouldn't I get a paycheck?\"":
            pass
    "Sophia froze for two seconds, then burst into a bright, sudden laugh."
    s hap "Alright, alright! I certainly can't mistreat my little Research Assistant. Let me think..."

    stop bgm fadeout 1.0
    # Proceed to the next scene (Philo arrives with soup)
    jump interlude_special_ingredient

# Interlude: The Special Ingredient
label interlude_special_ingredient:

    play music philo fadein 1.0 fadeout 1.0
    # Continue in the library
    scene library
    with fade

    # Sophia is already present from the previous scene
    show sop:
        xpos 1960 - 500
    with dissolve

    "Suddenly, a whirlwind of footsteps burst into the library."
    
    # Philo rushes in from the right
    show phi:
        xpos 500
    with moveinleft

    "Philo skidded to a halt in front of you, clutching a bag to her chest, beaming like a miniature sun."

    p fun "—I'm baaack!! Guess what I brought?!"
    "Before you could react, a bowl of hot soup was thrust into your hands."
    "The color was still a bit... questionable... but the taste— It was actually delicious."
    "The sourness was gently cradled by a subtle sweetness. The broth was clean, as if perfectly filtered, carrying a faint, indescribable fragrance."
    "Your empty stomach was instantly satisfied, and the brain fog from hours of reading cleared away."
    menu:
        "\"......Philo, this is genuinely good.\"":
            pass
    "For a split second, she froze. Then, her eyes lit up with blinding intensity."
    p fun "Waaaaah, really?! That's great! Looks like that {b}super-special ingredient{/b} I found really worked!"
    "Sophia turned her head to watch you both."
    p nor "I knew it! I knew that special ingredient was the key!! I was worrying the whole way back if you guys would like it!!"
    "She was practically dancing with joy, acting as if she had just stumbled upon all the good luck in the world."
    "You were about to add another compliment when you caught a subtle shift in your peripheral vision."

    "Sophia was smiling. Not her usual polite smile, nor the mask of forced composure she had been wearing recently."
    "—It was a genuine smile. A smile of being touched, carrying a trace of relief."
    "Her shoulders sank imperceptibly, as if the heavy stone that had been crushing her since last night was finally lifted, just a little."
    s hap "......It really is delicious."
    "You froze. Sophia rarely praised anyone, even in cooking class—her standard had always been \"strictly utilitarian.\""
    "But today, her tone held a warmth you hadn't expected."
    "Philo immediately leaned in close."
    p fun "Sophia likes it too?! See? See?! Do I have talent or what?! Maybe I'll open a restaurant in the future?!"
    s hap "It's very tasty. Thank you, Philo."

    with vpunch
    "Philo literally jumped for joy."
    "And seeing that look of relief wash over Sophia's face... It calmed your heart even more than the warm soup did—"
    "As if the world was quietly returning to an order that could be understood."

    jump library_hypothesis_promise

# The Library: A Hypothesis and A Promise
label library_hypothesis_promise:

    scene library
    with fade

    hide philo with dissolve
    show sop nor
    with dissolve

    "After lunch, you and Sophia returned to the table in the library."
    "The sunlight rested on her open notebook, casting a light that made everything seem just a little more ordered than before."
    "Sophia slid the organized papers toward you."
    s nor "Alright. Let's try to connect the dots between these papers."
    "She drew lines between the text, explaining as she wrote—not like a professor lecturing, but like someone sharing a story she had finally pieced together."
    s nor "First, these papers made me realize something: just because a thing retains its shape, doesn't mean it's alive." 
    s nor "Some materials can maintain an 'inherent form' without any life at all. The fact that Ashers keep a human shape... might follow the same logic."
    "You nodded. This was much easier to accept than the morning's results."
    s nor "Then there's the sound. It sounds like language, but perhaps it's just... a repetitive vibration." 
    s nor "Ocean waves, rock strata, metal—they all generate their own rhythms 'automatically,' simply because their structure vibrates, not because they are speaking."
    "As she reached this point, her tone finally lightened."
    s nor "So, we shouldn't be asking, 'What are the Ashers trying to say?' We should be asking—'Is there a pattern to this vibration?'"
    s hap "That is a direction we can actually research and verify."
    s nor "As for those repetitive sound waves... the literature mentions a phenomenon: before a system completely shuts down, it leaves behind random electrical impulses."
    s nor "They sound like signals, but they are actually meaningless."
    "Sophia looked up, meeting your eyes."
    s nor "If we put all this together, we get a relatively realistic hypothesis: Ashers might just be 'residual structures retaining form.' The sounds they make are structural vibrations, not language."
    "You let out a breath— It sounded cold and clinical, but it was infinitely better than \"incomprehensible\" or \"unknown life status.\""
    show report as dissolve
    "Sophia turned her notebook toward you, showing you her conclusion:"
    "{i}Research Direction: Analyze the \"Vibration Patterns\" of Ashers.{/i}"
    "{i}Goal: Not to prove if they are alive, but to figure out why they \"still produce sound.\"{/i}"
    hide report as dissolve
    "She looked up again, and in her eyes, you saw the return of the Sophia you knew— The Sophia who could understand the world, the Sophia who was capable."
    
    menu: 
        "\"So, what do you need me to do?\"":
            pass
    "Sophia let out a short laugh and gently tapped your forehead."
    s hap "You just need to stay with me. That’s enough."
    s nor "I'll handle the analysis. You’re just responsible for making sure I don't collapse in front of the computer."
    "Suddenly, a thought struck her, and she covered her mouth, giggling."
    s hap "Do you remember this morning when we discussed your wages? I've decided. I can ...be hired to be your personal chef for life."

    menu:
        "\"...Sounds too good to be true.\"":
            pass
    s nor "It is not. My family runs a restaurant. I was dragged into the kitchen to help since I was a kid. I can cook almost anything. Fried rice is just the simplest dish."

    "You realized this was the perfect moment to claim your reward. "

    menu:
        "\"Then I won't ask for much... Just cook through the entire menu for me. Just once is enough.\"":
            pass

    "Sophia paused for a moment, as if calculating the workload, or perhaps realizing for the first time just how bold your jokes could be." 
    "But then—she smiled."
    "She dropped the teasing look, looked into your eyes, and spoke quietly."
    s hap "......Okay. When this research is over, I will cook everything for you."

    $ f_s += 1

    "You were stunned. You had only meant to help her relax, but she had given you such a sincere and gentle promise in return."
    "Sophia withdrew her gaze and picked up her pen again."
    s nor "So, if you want to eat that 'Full Menu' sooner rather than later... we'd better get to work."
    "For some reason, you suddenly felt an overwhelming desire to work your hardest."

    stop philo fadeout 1.0
    # Proceed to Night 6
    jump night_6_echoes

# Night 6: Echoes in the Gymnasium
label night_6_echoes:

    play music night fadein 1.0 fadeout 1.0
    scene library 
    with fade

    show sop nor 
    with dissolve

    "After finishing the literature review for the day, Sophia stood at the door, looking at you for a long time."
    s shy "......Would you be willing to go to the gymnasium with me? I want to... see them again."
    "This was the first time she had actively invited you."

    menu:
        "Nod":
            pass

    # Transition to the Gymnasium
    scene gym_2
    with fade

    show sop nor
    with dissolve

    "The gymnasium at night was so quiet that only echoes remained."
    "Sophia led you to the three Ashers—her parents and her sister."
    ah "...o...o..."
    "It was a mechanical, monotonous single syllable—devoid of any inflection. Like a broken radio, tirelessly repeating the same damaged frequency."
    ah "...o...o..."
    s sad "......She's repeating the same phrase today, too. It's the same every single day. Yet, I still can't figure out what it means."
    "Her tone was calm, but underneath, you could feel the torture of \"knowing your family is right in front of you, yet being unable to truly reach them.\""
    "Thinking back to the day's research, you hesitated before asking:"
    "Yet, Sophia always found a way."
    "Armed with the formulas she derived today, she managed to reframe this crushing death into nothing more than a difficult math problem—one she had already found the method to solve."

    menu:
        "You recalled the question that kept you tossing and turning last night,  you hesitated before asking:"
        "\"......Sophia, what do you hope to get from the Ashers?\"":
            pass

    "Sophia turned her head. Her gaze was clear, and there was even a trace of faint relief at the corners of her mouth."
    s nor "During the day in the library, when I was connecting those theories... it suddenly clicked." 
    s nor "Since sound is physical vibration, it is no longer an elusive 'supernatural phenomenon,' but 'data' that can be calculated and analyzed."
    "She reached out, tracing the silhouette of the Asher in the air. Her movements were gentle, and composed."
    s nor "As long as it is data, I can decode it."
    s nor "Just like a radio. As long as I find that specific frequency pattern..."
    "She turned around to look at you, a light shimmering in her eyes that was nearly reverent."
    s nor "If I can decipher this vibration... then it is 'communication,' not just an 'echo'. As long as I can understand what she is saying, we haven't truly parted ways."
    "Listening to her explanation, you couldn't help but nod."
    "Although using \"decoding\" to describe communicating with family sounded a bit strange, seeing her so convinced made the weight in your heart lift."
    "The logic was sound. The method was scientific. As long as you continued in this direction, it seemed everything really could go back to normal."

    menu:
        "\"...Sounds like a perfect plan.\"":
            pass

    "Sophia smiled. It was a sincere smile, one that had finally shed a heavy burden."
    s nor"Yes. Once I run the data verification tomorrow morning and find that frequency... everything will be solved." 
    "When that happens, it's my treat. You can pick any dish from our restaurant's menu, and I'll make it for you."
    "Her voice was calm, but you sensed the unease hidden within her words." 
    "It was like a ship at sea that had finally found its bearing, yet still had to face the unknown perils of the voyage ahead."

    #diary_2 show up
    show diary with dissolve
    "You stood with her for a while longer. Inadvertently looking down, you noticed a thin notebook wedged under the bleachers."
    menu:
        "Pick it up and hand it to her":
            pass
    #diary_2 disappear
    hide diary with dissolve
    "Sophia looked at the cover, her fingertips trembling slightly. You opened the first page:"
    "{i}Sis went to the lab again. She spends all day staring at those cold data points and formulas...{/i}" 
    "{i}Physics, structures, vibrations...{/i}"
    "{i}Ugh, it's so boring. I don't get why Sis loves that dry, dull stuff so much.{/i}"

    "Reading this, the corners of Sophia's mouth lifted involuntarily, but the smile was filled with bitterness."
    s bad"...She used to say that all the time. Whenever she saw me solving problems, she'll call me 'Dr.Sophia'."
    "You continued reading. The handwriting suddenly became cheerful and bouncy:"
    "{i}But it doesn't matter! No matter what Sis likes, I love Sis the most!{/i}" 
    "{i}Plus—Sis's birthday is coming up!{/i}" 
    "{i}I'm going to record a super surprise video~ Hehe, I finally learned how to make Sis's favorite fried rice!{/i}"

    menu:
        "\"......So, her favorite food really was fried rice.\"":
            pass
    "Sophia froze, then revealed a rare expression of helplessness."
    s sad "She's been praising me since we were little... even though it was just a very ordinary home-cooked meal."
    s sad "I thought she was just saying that casually..."
    "You continued flipping to the last page:"
    "{i}The cooking teacher confiscated my phone in the old locker next to the kitchen since she doesn't allow me to use it on class!{/i}"
    h "Oho—this isn't just a surprise, it's a huge clue."

    # Leaving the gym
    scene outside
    with fade

    "You left the gymnasium together. The night breeze blew past, seeming to scatter a bit of the heaviness that had pressed down on you all day."
    "Tomorrow might be the time when the answer is revealed. Thinking this, you walk towards the dormitory."

    stop night fadeout 1.0
    # Proceed to Morning 7
    jump morning_7_locker

# Morning 7: The Message in the Locker
label morning_7_locker:

    play music bgm fadein 1.0 fadeout 1.0
    # Scene: Dorm Morning
    scene dorm_m
    with fade

    "The next day, when you woke up early this morning, the bunk next to yours was already empty." 
    "Only a note from Sophia remained, written hastily yet scrupulously neat."
    # Displaying the note text
    show S_note with dissolve
    "{i}Sophia: \"I cannot wait for the answers any longer. As soon as I understand today's sound wave data, I can deduce exactly what the Ashers are.\"{/i}"
    "{i}\"I'm going to the lab to prepare first. Come find me whenever you wake up.\"{/i}"
    # Note disappear
    hide S_note with dissolve
    "The pen strokes were heavier than usual—a determination struggling to mask a deep-seated anxiety."
    "You sighed softly after reading it. Sophia probably hadn't slept at all."
    "Well, you understood her urgency. But then you remembered the diary you found last night."

    menu:
        "Find the Video":
            # This path unlocks the True Ending later
            $ f_s += 1 
            # Variable to track if we have the phone
            $ has_phone = True 
            jump morning_7_find_video

        "Go straight to Sophia":
            $ has_phone = False
            "You care about the experimental result as well, so you directly head toward the lab."
            jump morning_7_collapse

    stop bgm fadeout 1.0

# Branch: The Time Capsule (Find Video)
label morning_7_find_video:

    play music ne fadein 1.0 fadeout 1.0

    # Scene: Kitchen (where the locker is)
    scene kitchen
    with fade

    "You remembered the \"old locker\" mentioned in the sister's diary." 
    "It was time to confirm what was hidden there."
    "The old locker next to the kitchen looked mottled, as if time itself had taken bites out of it."
    "You pulled open the drawer." 
    "A dust-covered mobile phone lay quietly inside."
    "The screen lit up with a surprising clarity—"
    "As if it had been waiting, all this time, for someone to open it."
    "You tapped on the only playable video file."

    # Visual description of the video content
    show phone with dissolve
    "A girl with a ponytail appeared on screen, smiling so brightly it seemed she wanted to cram all the world's light into the camera lens."
    sister_video "(Waving at the camera) Sis!! Happy Birthday~!"
    "The camera shook as she presented a plate of fried rice. It looked ordinary, but it glistened like gold."
    sister_video "Look! I made it myself! It's not as good as yours... but I'll keep practicing! When you come back, I'll make it for you, okay?"
    "She seemed unable to stop smiling, her eyes curving into crescent moons."
    sister_video "And... Sophia. No matter what the future holds... I love you."
    "The video ended on her smile—earnest, shy, and full of life."
    hide phone with dissolve
    "The screen went black." 
    "The light in the room seemed to dim a shade in response, as if the sun had just set inside the phone."
    "You stood there for a long time, clutching the phone." 
    "A sensation welled up in your chest—you couldn't tell if it was warmth or a piercing pain."
    "You carefully tucked the phone into your pocket." 
    "You knew exactly what you had to do: Sophia needed to see this."

    # --- CRITICAL FLAG SETTING ---
    # This variable determines if the True Ending is possible
    $ has_phone = True
    $ f_s += 1
    
    stop ne fadeout 1.0
    # Merge back to the main timeline (The Lab Collapse)
    jump morning_7_collapse

# Morning 7 Collapse
label morning_7_collapse:
    
    play music bgm fadein 1.0 fadeout 1.0

    scene lab
    with fade

    show sop nor 
    with dissolve

    "The laboratory lights remained on, humming with a tension like a taut string." 
    "Sophia had been standing in front of the instruments since early morning, her expression so calm it felt unnatural."
    "As you entered, she had already finished adjusting the parameters."
    s nor "Today... we should be able to find the true underlying rule. As long as I can find the pattern, I can deduce the source of the sound."
    "You noticed her hands were trembling slightly. Was it nervousness, or the excitement of a result within reach?"
    menu:
        "\"Let's begin.\"":
            pass

    #show cha0tic pattern
    show chaotic with dissolve
    "Sophia activated the instrument. Immediately, a chaotic mess of colored lines spiked across the screen." 
    "She frowned and switched parameters. Still, the lines remained anarchic." 
    "She tried again. Same result."
    #disapear
    hide chaotic with dissolve
    s sad "......It might be an angle issue."
    "You noticed her fingertips were turning white from how hard she was pressing against the console." 
    "Sophia flipped through yesterday's notes, her speech speeding up slightly."
    s nor "Natural noise has moments of chaos... we just haven't found the right key identifiers yet..."
    "She continued to adjust the instrument." 
    "Five minutes later. The screen continued to spike erratically, like a madman's pulse."

    stop bgm fadeout 1.0
    play music sophia fadein 1.0 fadeout 1.0

    #show chaotic patter 
    show chaotic with dissolve
    #disappear
    hide chaotic with dissolve
    s bad "It's okay. We haven't ruled out all possibilities yet."
    "This was the first time she had actively offered an explanation." 
    "And the first time it sounded like she was comforting herself, rather than explaining the problem to you."
    "Sophia loaded a new program."
    s nor "As long as we find a repetitive segment... even a tiny fragment... it can be classified as structured vibration."
    "The search began." 
    "Result: No repetitive structure found."
    "Sophia's hands froze over the keyboard, as if she had forgotten how to move them."
    s afr "That's not right... That's not right... All natural vibrations have... at least a tiny bit of repetition..."
    "She looked up at you, and for the first time, you saw uncertainty in her eyes."
    s bad "Did I do something wrong?"
    "You shook your head. She fell silent."
    "Suddenly, as if grasping at a thought, she began flipping through the notes frantically—too fast, the sound of paper tearing filling the room."

    # Breaking this up to simulate frantic pacing
    s bad "Maybe there's too much background noise..." 
    s sad "Maybe the Asher material causes interference..." 
    s bad "Maybe my initial hypothesis wasn't rigorous enough..." 
    s afr "Maybe—"

    "You could hear it. These \"maybes\" weren't deductions." 
    "They were the final straws clutched by a drowning person before going under."
    "Finally, she stopped at a specific page. She took a deep breath and pressed Start."
    "Numbers flashed rapidly. Sophia stared at the screen, unblinking. Like a prisoner staring at their death sentence."

    #show screen with result
    show result with dissolve
    "System Alert: Search Complete." 
    "The moment the results appeared, the entire world seemed to freeze"
    "{b}Extremely High Randomness.{/b}"
    "{b}No Modeling Tendency.{/b}"
    "{b}Does Not Conform to Any Physical Pattern.{/b}"
    #disappear
    hide result with dissolve
    "Sophia sank into her chair as if her bones had been removed." 
    "She didn't cry. She just sat there, quiet. But that silence was far more terrifying than tears."

    s afr "......How can it be... so chaotic..."
    "She spread out all the literature, charts, and models on the table, looking at them as if they were written in an alien language."
    s afr "If it were life, there should be a reaction... If it were a physical phenomenon, there should be a law... If it were a residual system, there should be a decay trajectory..."
    "She raised her hand, as if trying to grasp an answer from the empty air."
    s afr "But now... it's none of them."
    "She stared at her own hands for a long time."
    s afr "Is it because I'm not good enough? Not smart enough? Not dedicated enough? Not hard-working enough?"
    "It wasn't a complaint. It was a trial, and she was the judge, jury, and executioner."
    "You suddenly realized— Sophia’s world is sustained by \"understanding the world.\"" 
    "And now, the world was telling her: \"You cannot understand me.\""
    "Sophia looked in the direction of the gymnasium, where her sister was. Her voice finally cracked."
    s afr "I just wanted to... know what my sister has become... I wanted to know if she is still... 'in there'..."
    "She bit her lip."
    s afr "But the more I research... the more I find I can grasp nothing. I have tried everything, yet I can't find even the slightest echo of her..."

    "In that moment, you saw a terrifying blankness flash in her eyes:" 
    "—Like someone who had suddenly lost the language of the entire world."

    "Sophia pressed her hands against the table, her shoulders trembling." 
    "She didn't cry. She didn't scream." 
    "You felt something that was once incredibly hard and unbreakable shatter."

    s nor "I... I'm so tired."
    "She closed her eyes."
    s sad "If even science can't find her... then where am I supposed to look?"
    s afr "If the world is disordered... then what is the meaning of my effort?"
    "A single sentence, and the air froze. You took a step closer, daring not to touch her, only offering your silent presence."
    "After a long time, she finally looked up. In her eyes was— Fear. True, unadulterated fear."
    s bad "......I don't know how to continue."
    "You understood: This wasn't a question. This was despair, deep in her marrow."
    "She buried her face in her hands."
    s afr "For the first time... I feel like I don't know how to live."

    # Proceed to Night 7
    jump night_7_ice_wall

# Night 7: The Wall of Ice
label night_7_ice_wall:

    # Scene: Lab at night
    scene lab_2
    with fade

    show sop nor 
    with dissolve

    "By the time you killed the lights in the laboratory that night, Sophia had returned to her usual silence." 
    "A silence so profound... it was unsettling."
    "As you stepped out, she suddenly called your name."
    s nor "......I'm sorry."
    "You froze. She lowered her eyes—it didn't look like an apology, but rather like she was announcing a verdict."
    s nor "Today... I showed you a shameful side of myself. I shouldn't have let my emotions affect you."
    "She took a deep breath, forcing her tone back into a mold of perfect rationality."
    s nor "I think... I should continue the remaining experiments on my own." 
    s nor "You've already helped me too much. I shouldn't... burden you any further."
    "Your chest tightened painfully. You wanted to say something, but she had already turned sideways, wiping her expression clean of any vulnerability."
    s nor "I'm fine. Really. You don't need to worry about me."
    "—It was the first time she offered you a smile that meant \"Access Denied.\"" 
    "Thin. Cold. Like a fresh layer of ice glazing over the features you had just begun to know."
    "She walked past you, heading toward the gymnasium." 
    
    hide sop
    with dissolve
    
    "You watched her silhouette dissolve into the end of the dim, yellow corridor."
    menu:
        "Next day":
            pass

    scene black
    with fade

# The Next Morning: The Loop
label morning_8_loop:

    scene kitchen
    with fade

    show phi nor 
    with dissolve

    "The next morning, you found Philo eating breakfast alone in the kitchen. Sophia's seat was empty."
    menu: 
        "\"......Where's Sophia?\"":
            pass
    "Philo shrugged."
    p nor "I saw her go back to the lab. I don't think she slept at all."
    # Transition to Lab
    scene lab
    with fade

    show sop bad
    with dissolve

    "You ran to the laboratory." 
    "Sophia was there, repeating the same test on the same data for what must have been the dozenth time." 
    "Her eyes were mapped with red veins."

    menu:
        "\"Sophia... did you sleep last night?\"":
            pass

    "She shook her head, expressionless."
    s afr "I just need to run a few more cycles... Maybe I'll find a variable I missed."
    "But a glance at the instrument told you everything: She wasn't repeating an experiment." 
    "She was {i}ritualistically{/i} repeating failure itself."

    scene lab_2
    with fade
    "She was like a prisoner trapped in a labyrinth of her own making." 
    "Desperately trying to grasp at something certain, anything to keep herself from falling into the abyss."
    "You reached out, stopping her hand before she could hit 'Start' again."
    menu:
        "\"Please, just take a break. Okay?\"":
            pass
    "Sophia froze for a moment, then gently, but firmly, pulled her hand away from yours."
    s bad "......If I stop now, there will be nothing left in this world for me to hold onto."
    "Her voice was so hollow it sent a chill through your bones."

    menu:
        "5 days pass":
            pass

    stop sophia fadeout 1.0

    scene black
    with fade

# Later: The Fried Rice
label day_7_breakdown:

    play music ne fadein 1.0 fadeout 1.0

    # Narrative transition
    "Morning came. You discovered Sophia was not in the lab." 
    "You searched everywhere—the library, the dorms, the kitchen..."
    
    scene gym_2
    with fade

    show sop bad 
    with dissolve

    "Finally, you found her in the darkest corner of the gymnasium."
    "She had her back to you, kneeling on the ground."
    "The air was filled with a familiar aroma—the scent of fried rice. She held a plate in one hand and a spoon in the other, trying to force food into the Asher's mouth—a mouth that wasn't even open."
    s afr"Sister."
    "The spoon struck against the hard surface of the Asher, letting out a sharp clink. The rice slid down the gray chin, falling onto the dusty floor."
    "Sophia acted like she didn't see it. She scooped up another spoonful, her tone sounding almost like she was begging to please."
    show spoon with dissolve
    s "Open up. I brought your favorite fried rice. I added extra ham this time, it's your favorite flavor... Let me feed you, okay?"
    "You heard her repeating her sister's name, over and over again. But the only response was the Asher's broken, mechanical repetition."
    Asher "...o...o..."
    s "You're saying it's yummy too, aren't you? Then eat some more..."
    "The sound of another spoonful of rice hitting the ground. It wasn't loud, but it felt like it struck right against your heart."
    "You opened your mouth, wanting to call her name. But your throat felt blocked, unable to make a single sound."
    "Because you knew—at that moment, the rational world known as \"Sophia\" had completely shattered."
    hide spoon with dissolve

    menu:
        "?? days pass":
            pass

    stop ne fadeout 1.0

    # Decide next jump based on whether player found the phone
    if has_phone:
        jump sophia_he_resonance
    else:
        # If the player missed the phone, they might go straight to Bad End
        jump sophia_be_fire

# True Ending: The Frequency of Love label sophia_he_resonance:
label sophia_he_resonance:

    play music te fadeout 1.0 fadein 1.0

    scene dorm_n
    with fade

    show phi nor
    with dissolve

    "That evening, you and Philo sat on the stairs, chatting idly as the day faded."
    "When the topic turned to mobile phones, Philo suddenly patted your shoulder."
    p nor "Hey, by the way—did you look for her sister's phone?" 
    p nor "Didn't the diary mention she recorded a birthday video? Something like that... should be really important to Sophia, right?"
    "You shook your head, feeling that showing Sophia a record of the past right now would only cause her pain."
    p sad "Even so... if it were me, I'd want to see it. No matter how much it hurt, I'd want to know that I was loved."
    "It felt like someone had gently poked your heart." 
    
    "You gripped the phone in your pocket, suddenly realizing: Avoiding pain won't heal Sophia." 
    "What she truly needs... might be exactly that warmth that stings."
    "The night wind blew through the stairwell. In the direction of the gymnasium, a single, dim light was burning." 
    "Sophia was still there. Facing a world she could not decipher, all alone."
    "You took a deep breath, stood up, and told Philo:"

    menu:
        "\"I understand. I should go to her.\"":
            pass

    hide phi
    with dissolve

    # --- Scene 2: The Gymnasium (Resonance) ---
    scene gym_2
    with fade

    show sop bad
    with dissolve

    "The gymnasium was as silent as a sealed well." 
    "Sophia sat before the Ashers of her family, surrounded by piles of experimental records from the past few days, as if she were merging with them."
    "On the ground lay her detection instruments—spectrometers, recording arrays, data comparison charts."
    s afr "Last night... I ran every experiment again. Periodicity, electrical signal decay, random noise..." 
    s afr "None of them hold up. The sounds the Ashers make... are meaningless."
    "Her voice was light, like a ghostly whisper drifting from a place very far away."
    "You didn't argue. Instead, you took her sister's phone out of your pocket." 

    #phone again
    show phone with dissolve
    "The moment the screen lit up, Sophia's hand trembled slightly. You said nothing, simply placing the phone in front of her."
    "The light from the video illuminated her face. Fried rice. A birthday. Laughter."
    sister_video "Sis, I love you."
    "Sophia covered her mouth, her whole body trembling as if she had been hollowed out." 
    "After the video ended, the only sound left in the gymnasium was her breathing—broken and rapid."
    #phone disapear
    hide phone with dissolve
    "You placed the phone right next to the Asher." 
    "Two sounds rang out simultaneously—the tail end of the video's \"I love you,\" and the Asher's faint, repetitive, broken syllables."
    "Sophia froze instantly. She grabbed the phone and began inputting something into the experimental device. She pressed record."
    "She played the sister's voice from the end of the video again softly:"
    "...Sophia, I love you."
    "The instrument captured the sound wave, displaying a clean, regular curve on the screen." 
    "Then—Sophia switched to the Asher's input channel. The Asher's intermittent, chaotic voice sounded again:"

    Asher "...o...o...o..."
    "The screen jumped with a mess of static, dense with noise, looking like a meaningless error." 
    "Sophia stared at the screen."
    "You also realized that those two waveforms—the one representing 'love,' and the one representing 'noise'..." 
    "Their rise and fall, their frequencies, even the trembling rhythm of them—they bore a shocking resemblance."

    "Sophia's movements stopped dead. It was as if someone had yanked her up from the deep sea." 

    #show side-by-side wave graph picture
    show two_1 as dissolve
    "She overlaid the \"Sister's Audio\" and the \"Asher's Sound\" in the same spectral window."
    "The next second—inside the chaotic static on the screen, an extremely faint, almost imperceptible point of overlap appeared."
    "Sophia held her breath. She twisted the dial to crank up the contrast."
    "The noise began to fade, and a pattern slowly emerged."
    "The Asher's voice sounded again:"
    hide two_1 as dissolve
    Asher "...o...o..."
    "The instrument filled in the incomplete waveform with a similar rhythm. Sophia's pupils slowly dilated." 
    "Once more:"
    Asher "...o...ov..."
    "The screen flickered. A voice, almost buried in the noise, was being reconstructed."
    "Sophia's fingertips were trembling violently."
    s bad "This is... impossible..."
    "The Asher emitted a third vibration:"
    Asher "...sop.....ov..u"
    #change to same pattern
    show two_2 as dissolve
    "The waveforms overlapped instantly. Without a single margin of error, they fit seamlessly—like two long-lost puzzle pieces finally finding each other."
    "That was not a coincidence of data. That was a resonance of souls."
    "Finally, as expected, the instrument automatically pieced together the complete sentence:" 
    hide two_2 as dissolve
    #change to phone_2
    show phone as dissolve
    sister_video "{b}Sophia, I love you.{/b}"
    #phone_2 disappear
    hide phone as dissolve
    "The air in the gymnasium felt like it had been vacuumed out." 
    "Sophia stood rigid, watching the Asher's repetitive sound and her sister's words being restored, bit by bit, from the cold signals she had once called \"meaningless.\""
    "She slowly raised her head. A faint light flashed on the Asher's chest." 
    "The Asher spoke one last time— The voice was no longer broken, no longer like noise:"
    #asher picture show up
    Asher "{size=+5}Sophia, I love you.{/size}"
    #asher picture disappear

    "Even though she had become an Asher, she was still terrified her sister couldn't hear her."
    "That is why she repeated it over and over, never stopping—these most important words she so desperately wanted to convey to her beloved sister."
    "You stood rooted to the spot. You finally understood the meaning of the words the Asher had been repeating all along."
    "\"Sophia, I love you.\""
    "It turned out the Asher's voice wasn't meaningless. It was the words they wanted to convey most when they were alive." 
    "Sophia could no longer hold back. She lunged forward, reaching out with a trembling hand, trying to touch that illusory silhouette."

    s shy "...I love you too." 
    s shy "Did you hear that? Big sister... loves you the most too."
    "As if finally hearing that long-awaited answer, you seemed to see a smile on the Asher's face—just like the sister's smile in the video." 
    "Then, her body gradually scattered, the dust dancing in the light like soft snow."
    "Sophia's legs gave out, and she collapsed to the floor. She finally cried out loud."

    scene black
    with fade

    # --- Scene 3: The Morning After ---
    
    "You didn't sleep well that night." 
    "Sophia cried in your arms until she passed out from exhaustion." 
    
    "When you carried her back to the dorm later, her hand was still tightly clutching the phone that had told her the truth." 
    "She refused to let go. As if afraid that if she let go, that \"I love you\" would disappear again."

    scene dorm_m
    with fade

    "It wasn't until first light that she slowly woke up beside you." 
    "There were faint tear tracks on her eyelashes, but she was quieter than she had been at any point in the last few days."

    "You thought she would remain silent. But she took a deep breath and said softly:"

    s shy "...I want to make breakfast."

    "You were stunned. She stood up, her expression holding a long-lost clarity, like a diver who had finally surfaced from the deep."

    # --- Scene 4: The Kitchen Finale ---
    scene kitchen
    with fade

    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    "You went to the kitchen. Hearing your plan, Philo was so excited she almost dropped her spoon." 
    
    "Sophia tied on her apron, her movements skilled, as if returning to a time long before the breakdown." 
    "The aroma of fried rice slowly drifted through the air."

    "Soon, the fried rice was on the table. Philo unceremoniously took a huge bite."

    p fun "Ehh... wait a minute. This taste... it's... the taste of super happiness!"
    "Sophia looked at you and Philo, smiling with a hint of shyness."
    s nor "...Yesterday, I finally figured something out."
    s shy "I've always... been used to grasping the world with logic. Numbers, structures, equations—I thought as long as I could fit everything into these frames, I wouldn't be afraid."

    "She paused, exhaling softly."

    s nor "So I tested the Asher as a biological organism, analyzed it as matter, parsed it as vibration." 
    s nor "I tried so hard to force my sister... into a system I could understand."

    "She lowered her head, a bitter, self-deprecating smile on her lips."

    s sad "But I never expected—the moment I was closest to the truth wasn't under a microscope, nor in a spectrometer."
    s sad "It was... the moment I saw her as my sister."

    "The air grew quiet, leaving only the residual heat from the stove. She whispered the words:"

    s shy "I almost... because of my own stubbornness, missed the last words she left for me."
    s shy "I love you."

    "Philo looked like she was about to cry."

    menu:
        "\"Welcome back, Sophia.\"":
            pass

    "Sophia froze for a second, then truly smiled." 
    "This smile wasn't forced, wasn't propped up. It was a smile of truly letting go."

    "Sophia cleared her throat, her tone suddenly turning serious."

    s nor "By the way... about that 'Long-term Meal Ticket' you mentioned earlier..."

    "You almost choked on your own saliva."

    menu:
        "\"Ah, that was just a joke—\"":
            pass

    s nor "My family runs a restaurant. I can make a lot more than just fried rice."
    s shy "Later on... if you're willing..."
    
    s shy "...I can become your personal chef for life."

    p fun "Wait wait wait—what about me? Can I join as well?"

    "Sophia sighed softly, but her smile was gentler than anyone else's."

    s hap "Alright, alright. There's enough for everyone."

    "Laughter lit up the kitchen, echoing softly. Like a new life, quietly beginning."

    #show trur ending picture

    scene TE with fade
    pause 5.0

    stop te fadeout 1.0
    # End of Route
    return

# Normal Ending: The Last Supper
label sophia_be_fire:

    play music ne fadeout 1.0 fadein 1.0
    # --- Scene 1: The Deceptive Calm ---
    scene kitchen
    with fade

    "You had just returned from outside when the faint, rhythmic sound of a spatula hitting a wok drifted from the kitchen."

    show phi:
        xpos 500
    with dissolve
    show sop:
        xpos 1960 - 500
    with dissolve

    p nor "Huh? Sophia is cooking? Didn't she barely eat anything all day?"

    "You exchanged a glance, a strange unease rising in your hearts." 
    "You pushed open the kitchen door—"

    "Sophia stood at the stove, flipping the rice with practiced ease." 
    "The aroma was familiar: her signature fried rice."

    "But her silhouette... was too quiet. Stillness, absolute and unnatural."
    "When Sophia turned around, her face wore a gentle smile you hadn't seen in a long time."
    s hap "You're back. I wanted to make something for you today."
    "Philo's eyes lit up instantly."
    p fun "Wow! Sophia is cooking! Does this mean... you've finally thought it through?"
    "Sophia's explanation is clear, so you nodded."
    s hap "Mhm. I've... decided to stop the experiments."
    s hap "My family turning into Ashers is a fact. It's not a disease, nor is it an anomaly that can be reversed."
    s hap "I think... it's time to accept their departure."
    "Philo looked as if she had finally let out a breath she'd been holding for days."
    p nor "That's great! I knew it, you were pushing yourself too hard!"
    p smi "From now on, let's just live together! We can eat, chat, and wait for the world to get better—"
    "As she spoke, she secretly wiped the corner of her eye."
    "But you stared at Sophia's smile, feeling something was wrong." 
    "Has she really pulled herself together? Your logic and intuition were screaming in doubt."
    "But what if it were true? Isn't this what you wanted? Despite your suspicions, You wanted to believe."
    menu:
        "\"Congratulations.\"":
            pass

    "When Sophia served the fried rice, her tone was unexpectedly light."
    s hap "Come, taste it. This might be... the best batch I've ever made."
    "You ate a dinner that was strangely quiet, yet warm." 
    "Philo was completely immersed in the joy that \"Sophia is finally okay.\""
    "Sophia's eyes were unnaturally bright under the lights—like someone who had already made a final decision."

    scene black
    with fade

    # --- Scene 2: The Fire ---

    "You fell asleep amidst your unease, only to be jolted awake by the faint, acrid smell of smoke." 
    "You looked out the window and saw a glow in the direction of the gymnasium."

    scene dorm_n
    with fade

    "You sat up violently and frantically shook Philo awake."

    show phi ang 
    with dissolve

    p ang "(Groggy) ...Smoke? ...Is there smoke outside?"
    "The next second, her expression changed completely."
    p sad "Wait... the direction of the smoke... It's— {b}The Gymnasium.{/b}"
    "The two of you sprinted out."

    # Transition to fire scene (using red flash to simulate fire glow)
    scene gym_3
    with fade

    show phi ang
    with dissolve

    "The night wind sliced across your skin like knives." 
    "In the distance, the gymnasium was being swallowed by fire, looking like a collapsing sun."
    menu:
        "\"—Sophia!!\"":
            pass
    "But the fire was too massive to approach." 
    "You could only watch as the flames devoured the wooden beams, emitting a sound like a mournful scream."
    "Right at the entrance, lying on the ground, was a small notebook with scorched, curling edges."
    menu:
        "Pick it up":
            pass
    #show the last note of Sophia

    "It was Sophia's research log." 
    "Tucked inside was a torn-out page." 
    "The handwriting was hers—beautiful, calm, yet looking like it was written with the last breath before parting."

    show note with dissolve
    "{i}\"Thank you both. For this past while... I was truly happy.\"{/i}"
    "{i}\"To Philo: In the second half of this notebook, I have compiled recipes for all our family restaurant's signature dishes. \"{/i}"
    "{i}\"You have a gifted sense of taste. From now on... I am entrusting everyone's daily meals to you.」\"{/i}"
    "{i}\"「And to you... I am sorry. I know I promised to be your 'personal chef for life,' to cook the entire menu for you.\"{/i}"
    "{i}\" But it seems... I have to break that promise. This fried rice is the end. Forgive me.」\"{/i}"

    p sad "The same way... turning to ash..."
    "The last line was written somewhat messily, as if smudged by tears:"
    "{i}\"Don't be sad. I just... went home.\"{/i}"
    hide note with dissolve

    "The firelight trembled on the notebook—no, it was your hand trembling." 
    "Philo's knees gave out. She covered her face, her voice broken."
    p sad "I thought... I thought she really moved on..."
    p sad "She left all the recipes to me... She clearly had everything planned out..."
    p sad "I really, really thought she was getting better..."

    "You didn't speak." 
    "Because you knew— Sophia's meal wasn't a symbol of recovery." 
    "It was a farewell wrapped in tenderness."
    "She used her last ounce of strength to take care of you one last time," 
    "And then quietly walked toward the end of the world."
    "She believed the ash would bring her back to her family."
    "And you— In this hollow world, you would never again wait for her to say:"
    
    "{size=+5}I'll make breakfast.{/size}"

    "Sophia's NE: I'll always be with you"

    scene NE with fade
    pause 5.0

    stop ne fadeout 1.0
    return
