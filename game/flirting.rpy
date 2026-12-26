## Ruby (36), Gloria (42) and Kit (31). Optional conversations on both Fridays.
define ruby = Character("Ruby", color="#ff966e", image="ruby")
define gloria = Character("Gloria", color="#74ebd0", image="gloria")
define kit = Character("Kit", color="#ffa3d5", image="kit")

screen come_on(who, options):
    modal True
    frame:
        pos (0,493)
        xysize (1280,227)
        padding (42,10)
        background Solid("#140b10fc")
        vbox:
            spacing 5
            text ("Talking to " + GUEST_NAMES[who] + "    /    What does Larry say?") color "#ffe08a" size 22
            for i, line in enumerate(options):
                key ("K_%d" % (i+1)) action Return(i+1)
                textbutton ("%d     %s" % (i+1,line)) style "check_button" xsize 1196 ysize 51 action Return(i+1)
    key "game_menu" action Return(3)

label chat_up(who):
    if act == 1:
        if who in introductions:
            if who == 0:
                ruby "I'm still waiting for the tow truck. If you want to be useful, stand over there and look expensive."
                larry "It's the pose I was born in."
            elif who == 1:
                gloria "You're listening to Gloria Day, coming to you live from the only kitchen in town with a two-drink minimum."
                sal "You said you weren't recording."
            else:
                kit "Check your ear."
                larry "A quarter! Do I get to keep it?"
                kit "It's yours. Check your parking meter."
            return
        if who == 0:
            ruby "If you're my blind date, you're forty minutes late. If you're the tow truck, you're dressed beautifully."
            call screen come_on(who, ("I'm Larry. I do my best work with the top down.", "What happened to your car?", "I'll let you keep an eye out for him."))
        elif who == 1:
            gloria "Gloria Day. Midnight to four on WINK. Give me ten seconds of dead air and I'll tell you what a man's afraid of."
            call screen come_on(who, ("I listen to you in bed every night.", "What do you put on when you get home?", "I'll give you the ten seconds."))
        else:
            kit "Kit Valentine. I need a volunteer with a wedding ring and very little attachment to it."
            call screen come_on(who, ("Give me a minute. There's a chapel across the street.", "Can you make a bad first impression disappear?", "I'll ask around."))
        $ introductions[who] = _return
        if who == 0:
            if introductions[who] == 1:
                larry "I'm Larry. I do my best work with the top down."
                ruby "So does my mechanic. His wife got him an apron for Christmas."
                larry "I can see my whole suit reflected in her sunglasses. It looks better at that distance."
            elif introductions[who] == 2:
                larry "What happened to your car?"
                ruby "I put it through a plate-glass window at sixty. Stunt double. The director got it in one."
                larry "Then why the tow truck?"
                ruby "My date parked in a fire lane. That's him inside with his wife."
                larry "I take a respectful step away from the curb."
            else:
                ruby "Six foot, little mustache. Possibly running."
        elif who == 1:
            if introductions[who] == 1:
                larry "I listen to you in bed every night."
                gloria "We've got a name for men like you at the station."
                larry "Do I want to hear it?"
                gloria "Our entire advertising demographic."
            elif introductions[who] == 2:
                larry "What do you put on when you get home?"
                gloria "The kettle. I sit on the counter till it whistles. All night long I have to know exactly when a thing ends."
                gloria "I like being a little surprised."
            else:
                larry "I give her ten seconds. She gets to eight before she takes my hand."
                gloria "Sorry. Reflex. I thought you were reaching for the dial."
        else:
            if introductions[who] == 1:
                larry "Give me a minute. There's a chapel across the street."
                kit "I married my last assistant. We split everything down the middle."
                larry "How'd he take it?"
                kit "His feet moved to Reno."
            elif introductions[who] == 2:
                larry "Can you make a bad first impression disappear?"
                kit "Sure. Close your eyes."
                larry "I do. A thumb brushes my cheek. Something small and warm goes missing."
                kit "Open them."
                larry "Hi. I'm Larry."
                kit "Much better."
            else:
                kit "Try the bartender. He's got three."
        return

    if who in rendezvous:
        if rendezvous[who] == 3:
            larry "We exchange the little nod of two people who ended a conversation at exactly the right time."
        elif who == 0:
            ruby "Your left foot's getting better. You can tell the other one I said so."
        elif who == 1:
            gloria "I'm keeping that tape, Larry. I may need it on a bad night."
        else:
            kit "Don't tell anybody how I did it. Especially me."
        return

    if who == 0:
        if introductions.get(who) == 3:
            ruby "He did run. Lost a loafer at the corner. Ruby, by the way."
        elif introductions.get(who) == 1:
            ruby "Top down. I remember you. I thought of a comeback on the way home. Absolutely filthy. Waste of a good drive."
        elif introductions.get(who) == 2:
            ruby "They towed him. His wife bought me a drink. I'm Ruby, by the way."
        else:
            ruby "Ruby. I crash cars for a living. You look like you could do some damage on a dance floor."
        call screen come_on(who, ("Want to take me for a spin?", "Can I get a lesson in falling for you?", "I'll leave you the floor."))
        $ rendezvous[who] = _return
        if rendezvous[who] == 1:
            larry "Want to take me for a spin?"
            ruby "Put your hand on my waist. A little higher. Larry, that's my shoulder."
            larry "She turns me under her arm. I come out the other side with a part in my hair I've been trying to get since eighth grade."
            ruby "You free Sunday?"
            larry "Yes."
            ruby "Good. Wear something you don't mind getting glass in."
        elif rendezvous[who] == 2:
            larry "Can I get a lesson in falling for you?"
            ruby "Chin in. Knees loose. Let me catch you."
            larry "She does. For a second I'm looking up at her and the whole ceiling is doing thirty."
            ruby "You can open your eyes now."
            larry "I'd like another lesson."
        else:
            ruby "I'll try to leave you some of it."
        if rendezvous[who] != 3:
            ruby "Hey. How come your reflection sat that one out?"
    elif who == 1:
        if introductions.get(who) == 3:
            gloria "There he is. The only man in town who ever gave me ten seconds of peace."
        elif introductions.get(who) == 1:
            gloria "Well, if it isn't the man I go to bed with. You should see your face."
        elif introductions.get(who) == 2:
            gloria "I bought a new kettle. No whistle. I sat there like a fool for twenty minutes thinking about you."
        else:
            gloria "Gloria Day. I'm taping a little piece about the gentleman who comes up here every Friday."
        call screen come_on(who, ("Can I dedicate something to the prettiest voice on the dial?", "Turn that thing off and ask me anything.", "I'll get out of your recording."))
        $ rendezvous[who] = _return
        if rendezvous[who] == 1:
            larry "Can I dedicate something to the prettiest voice on the dial?"
            gloria "You're on."
            larry "This one's for Gloria. From a secret admirer who'd like to be considerably less secret."
            gloria "Larry, honey, that's a lovely dedication. Next time wait till I ask before you give out your home number."
        elif rendezvous[who] == 2:
            larry "Turn that thing off and ask me anything."
            gloria "Click. All right. What's the first thing you do when you get home from a place like this?"
            larry "Leave the television on while I take my shoes off. So it sounds like I interrupted somebody."
            gloria "I get off at four. There's a place on Linden that does breakfast all night."
            larry "I know it."
            gloria "Good. Interrupt me."
        else:
            gloria "Hold the door a second. I like the sound of the rain."
        if rendezvous[who] != 3:
            gloria "Listen to the beginning of this tape. That's you asking me the same thing. I made it last winter."
    else:
        if introductions.get(who) == 3:
            kit "Any luck with that wedding ring? Never mind. I found one in a hat."
        elif introductions.get(who) == 1:
            kit "I checked. The chapel's open till two. You still feeling brave?"
        elif introductions.get(who) == 2:
            kit "Hi. I'm Kit. I was hoping you'd come back for a third first impression."
        else:
            kit "Kit Valentine. Pick a coat. Any coat."
        call screen come_on(who, ("Is there a trick where you give me your number?", "Show me something you never do on stage.", "I'll let you get back to work."))
        $ rendezvous[who] = _return
        if rendezvous[who] == 1:
            larry "Is there a trick where you give me your number?"
            kit "Check your breast pocket."
            larry "There's a little card in there. Seven digits and a lipstick print."
            kit "If my mother answers, say you're the charming one. She's running a pool."
        elif rendezvous[who] == 2:
            larry "Show me something you never do on stage."
            kit "Promise you won't laugh?"
            larry "She takes my hand. Her fingers shake a little."
            kit "I get nervous. Every single time."
            larry "Me too."
            kit "I know. You just tried to put your hand in my pocket instead of yours."
        else:
            kit "Keep an eye on your watch. I mean that literally."
        if rendezvous[who] != 3:
            kit "One more trick. Count the coats. Now count the shadows."
            larry "I get two different numbers."
    return
