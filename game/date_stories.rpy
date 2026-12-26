## Each row is a prompt followed by three (button, points, Larry, partner) responses.
## Keep both interactions within a location independent of their order.
define DATE_HINTS = (
    ("I know what the lead actor looks like. Watch the woman driving his car.", "I'm trying to get my name on the door. It's my shop now."),
    ("Six hours of callers telling me their troubles. I'd like someone to ask me a question for a change.", "That red light means half the county can hear us. A few things are just ours."),
    ("There's one person on this pier I can't fool. She's about three feet high.", "I want to try the new act without my ex. I need someone who can keep a secret."),
    ("My mother's moving out of the apartment upstairs. She says she can't take a garden with her.", "I want her to know she'll still have a reason to come over.")
)

define DATE_BEATS = (
    (
        ("Here comes the bridge jump. See the little white glove just before the car leaves the ramp?", (
            ("Wave back at the screen.",1,"I wave. The family in the next car waves back.","That's my signal to the camera guy. Congratulations. You just bought a station wagon."),
            ("Ask why the driver takes one hand off the wheel.",2,"You had time to wave?","One frame. My dad's in the hospital. I promised him he'd know which one was me."),
            ("Explain how you'd have done the jump.",0,"First thing I'd do is get a running start.","Excellent. That's also how we get rid of the producer."))),
        ("This car's been in nine pictures. The studio wants the hood signed before they auction it.", (
            ("Give Ruby the paint pen.",2,"Big letters. Make them pay extra for the last name.","Ruby Delgado. There. First time I ever got billing above the headlights."),
            ("Sign it ‘Larry and friend.’",0,"I get as far as the L before the pen leaves my hand.","Lovely. I'll turn that into a little drawing of a boot."),
            ("Offer to take a souvenir picture.",1,"Hold it right there. Say deductible.","Keep that one. I like the way the flash bounced off your teeth."))),
        ("This one's for my first picture as stunt coordinator. They want a hero to come through that windshield.", (
            ("Volunteer Larry's face.",0,"For love or money, this face is available.","I've got a medical form with a little box for men like you."),
            ("Ask Ruby to walk you through the shot.",2,"Show me where you'd put the camera, boss.","Boss. Say that again while I get used to it."),
            ("Suggest a dummy in Larry's suit.",1,"The jacket's done most of my acting for years.","I was hoping you'd offer. We can afford to lose the lapels."))),
        ("Two magnetic signs in the drawer. ‘Delgado Motor Works’ and ‘Pretty Fast for a Girl.’ Which one goes outside?", (
            ("Put Delgado Motor Works over the door.",2,"I straighten it. Then I back up to see it from the street.","Dad'll be able to read that from the bus. That's just about perfect."),
            ("Ask which one gets more business.",1,"What does your advertising department think?","You're leaning on her. She's trying to open a drawer."),
            ("Make the second one bigger.",0,"Bigger letters. And maybe a wink.","I bought this place to stop hearing that sentence.")))
    ),(
        ("The waitress put two cups down before we even sat down. Guess what I drink.", (
            ("Order for both of you.",0,"Two black coffees. I'm a regular.","So am I. That's why she's already bringing me tea."),
            ("Ask what she drinks after a bad show.",2,"Rough shift? What helps?","Tea. Honey. Somebody who doesn't say I sound taller on the radio."),
            ("Trade your cup for her chipped one.",1,"Allow me. I'm certified in minor acts of chivalry.","Careful. That's the cup they give you when they know your name."))),
        ("The cook made a heart out of blueberries. It's a little lopsided.", (
            ("Make a second crooked heart.",1,"I borrow a berry. Mine looks like Ohio.","I've had worse blind dates in Ohio."),
            ("Ask the cook for a better heart.",0,"I can get us a fresh stack.","He came in early to do that. His wife used to do the fruit."),
            ("Ask why the cook knows it's a date.",2,"Just how many people did you tell I was coming?","Him. The waitress. My sister in Akron. I might have mentioned it during traffic."))),
        ("My first audition tape. Twenty years old. I forgot how scared I sounded.", (
            ("Ask if she wants company while she listens.",2,"Want me here or out getting tea?","Here. Hold this end of the headphones. We only have one good pair."),
            ("Try out your announcer voice over it.",0,"Coming to you live from the bottom of my diaphragm—","And there goes the only copy of my first sentence."),
            ("Tell her your first job was terrifying too.",1,"I once called a customer Dad. He was buying a belt.","I once gave the weather for Pittsburgh. We were in Fresno."))),
        ("The morning guy's stuck in traffic. I need thirty seconds to get him on the phone. We're live.", (
            ("Announce your date to the whole county.",0,"Good morning, America. Guess who took Gloria Day to breakfast?","Our next caller is my mother. You can take that one."),
            ("Read the weather card. Leave her name out of it.",2,"Clear skies east of Linden. Looks like a good morning to take the long way home.","Twenty-nine seconds. And you left me one to say thank you."),
            ("Read the lost dog notice.",1,"A little terrier answers to Gerald. Allegedly.","We found him on Tuesday. He'll be thrilled to be back in the news.")))
    ),(
        ("The girl at the balloon stand's been saving tickets for that velvet rabbit. I'm short one.", (
            ("Hand over your ticket without making a production of it.",2,"I slip mine into the pile while the kid's counting.","Nice pass. You ever think about a career in petty larceny?"),
            ("Challenge the kid to double or nothing.",0,"I offer her a sporting chance.","She's seven, Larry. And she owns you now."),
            ("Buy another round.",1,"Three darts later the man gives me a ticket for persistence.","He was aiming for pity. Take the win."))),
        ("At the top of the wheel I can see my old theater. My name's still in the small letters.", (
            ("Promise to make her famous.",0,"Stick with me. I know people.","I know the same people. They owe me money."),
            ("Ask what the marquee should say.",2,"Tell me what you want up there. I'll picture it.","Kit Valentine. One night only. Then, in very small letters, extended indefinitely."),
            ("Offer her your binoculars.",1,"They came free with a tank of gas.","Look at that. Somebody finally fixed the G in MAGIC."))),
        ("The cabinet has a false back. I'm trusting you with that. Now, where should I stand?", (
            ("Offer to disappear so she can stay in the spotlight.",2,"Put me in the box. You get the bow.","The last man in this act took the bow and the good towels."),
            ("Mark her spot with tape.",1,"I tear off an X. It's a little crooked.","It's on the right side of the trapdoor. That's a first."),
            ("Show her how easily you spotted the trick.",0,"You can see daylight through here from row six.","That's an exit sign. Row six has better manners."))),
        ("There's a folded note under the rabbit. Read it to yourself.", (
            ("Read it out loud in a stage whisper.",0,"‘Will you stay after the show?’ My voice carries beautifully.","So does the stage manager's. He's just told the entire crew."),
            ("Write ‘yes’ on the back and put it under her hat.",2,"I let her find it. My hands are sweating through the pencil.","You just made me blush in front of a rabbit."),
            ("Give her a private thumbs-up.",1,"I keep it below the footlights.","Good. He gets jealous. The rabbit, I mean.")))
    ),(
        ("Mom used to make me pick the ugliest bunch. Said those flowers had waited the longest.", (
            ("Ask which flowers she picked for herself.",2,"When she wasn't looking, what did you bring home?","Sweet peas. I'd hide them in a coffee tin on the fire escape."),
            ("Buy the biggest bouquet on the stand.",1,"I can barely see over it.","Neither can I. I think I just thanked a parking meter."),
            ("Tell her wilted flowers are a bad investment.",0,"I explain depreciation using a daisy.","You really do know how to make a girl think about death."))),
        ("An orchid for forty dollars. Or six little packets of seeds and enough left for the bus.", (
            ("Pick the orchid for the photo.",0,"It'll look terrific next to my lapel.","That was a remarkably short trip from my mother to your lapel."),
            ("Ask the florist for a sturdy plant.",1,"Something that can survive a move, please.","A cactus. Well, it'll get its own seat on the bus."),
            ("Let Vesper choose seeds for two windowsills.",2,"Three for her place. Three for yours. Compare notes.","She'll cheat. She'll start hers under the radiator. I can't wait."))),
        ("Mom's moving van comes at seven. I made her a cake. It broke coming up the stairs.", (
            ("Cut it into two pieces along the crack.",2,"There. One for each kitchen.","You know, I spent an hour trying to get that seam straight."),
            ("Volunteer to eat the evidence.",0,"I could have this whole thing gone in twelve minutes.","I know. You started while I was talking."),
            ("Cover the crack with icing.",1,"I make a little river of pink down the middle.","Looks like the map of the bus route. That's actually kind of sweet."))),
        ("From here you can see the window of Mom's new place. Second floor, over the bakery.", (
            ("Focus on the apartment and look inside.",0,"I think I can see her—","Move over, Larry. She's entitled to a curtain that works."),
            ("Turn the lens toward the moon and offer her a look.",2,"There's something up here I think you should see.","She taught me the names of all those dark spots. I haven't said them out loud in years."),
            ("Suggest bringing her up here tomorrow.",1,"We could bring a couple of folding chairs.","Three. I think you've earned a chair.")))
    )
)

label invitation:
    if person == 0:
        larry "Ruby, how would you feel about dinner and a movie?"
        ruby "Depends. How do you feel about dinner out of a little cardboard boat?"
        if rendezvous.get(0) == 1:
            larry "You said wear something I wouldn't mind getting glass in. So I wore the suit."
            ruby "I was counting on it."
        show screen date_activity(person,0)
        larry "Sunday at the Star-Lite. Ruby backs into the best space in the place without taking her eyes off me."
        ruby "Tonight they're showing my first picture. If you blink, you miss me. Don't blink."
    elif person == 1:
        larry "Gloria, I'm asking you out to dinner. I'm flexible about which end of the day we have it at."
        gloria "Four fifteen. Linden Diner. Wear the loud jacket. I'll be half asleep."
        if introductions.get(1) == 2:
            larry "I bring her a little silver whistle for her kettle. She puts it on her key ring."
        show screen date_activity(person,0)
        larry "It's still dark when I get there. Gloria's written my name in the steam on the window."
        gloria "Sit over here. For once I get to see who's listening."
    elif person == 2:
        larry "Kit, can I take you someplace where nobody knows you?"
        kit "Try the pier. My picture's only up at two of the booths."
        if rendezvous.get(2) == 1:
            larry "Your mother says hello. She asked me if I owned a decent pair of towels."
        show screen date_activity(person,0)
        larry "She meets me at sunset with a roll of tickets tied with a violet ribbon and a very serious expression."
        kit "I open solo tonight. I need to get my mind off it. You're my first choice for a distraction."
    else:
        larry "Vesper, may I take you out? Just the two of us. No velvet rope."
        vesper "I'm going to the flower market and then up six flights of stairs. You can carry things."
        larry "Is this a date?"
        vesper "I put on perfume to buy potting soil. Draw your own conclusions."
        if first_order == "box" or napkin.get("order") == "box":
            vesper "Mom still talks about the man who got her birthday cake home with the icing on top."
        show screen date_activity(person,0)
        larry "Half a block in, she catches me smelling my sleeve. I'm carrying a very small bag of dirt."
    return

label change_of_scene:
    if person == 0:
        if date_answers[0][0] == 1:
            ruby "Dad called. He caught the wave. He says the hero drives like a dentist."
        else:
            ruby "I did that jump five times. They used the one where I sneezed."
        ruby "Want to see where I put the pieces back together? I've got a key and half a bottle of something fizzy."
        show screen date_activity(person,2)
        larry "It's root beer. She opens it with a wrench."
    elif person == 1:
        if date_answers[1][1] == 2:
            gloria "My sister just called the diner for an update. I told her you were still here. She's out five bucks."
        else:
            gloria "Keep the receipt. I'm going to claim you as research."
        gloria "Come back to the studio with me. I want to play you something before the morning guy gets in."
        show screen date_activity(person,2)
        larry "She unlocks a door with a red light over it. This is the furthest I've ever gotten with a woman in broadcasting."
    elif person == 2:
        if date_answers[2][0] == 0:
            kit "See that little girl hugging the rabbit? She's got a front row seat tonight. I gave her my father's ticket."
        else:
            kit "My father sent flowers. The card said ‘Get a real job.’ He sends it every opening night."
        kit "Come backstage. I need an assistant for the dress rehearsal."
        show screen date_activity(person,2)
        larry "She leads me through the stage door. The dressing room mirror has one bulb left. She turns it on like it's Broadway."
    else:
        if date_answers[3][0] == 0:
            vesper "I can't believe you remembered the sweet peas. Put the tin on the ledge."
        else:
            vesper "The roof sticks a little. Give it a shove. The door, Larry."
        show screen date_activity(person,2)
        larry "Six flights of stairs. I spend the last one pretending I stopped to admire the handrail."
        vesper "I used to come up here to get away from her. Tomorrow I'll have the whole place to myself."
    return

label date_goodnight:
    if person == 0:
        if result == 2:
            ruby "I've got a confession. I had the brakes done yesterday. I didn't need to come here."
            larry "I had dinner before I picked you up."
            ruby "Good. We've both got terrible alibis."
            call moment(person,2)
            larry "I back into a fender. Somewhere under my elbow the horn gets a standing ovation."
            ruby "Next Sunday. You drive. I want to look out the window for a change."
        elif result == 1:
            ruby "You make a pretty good extra. Can you look surprised at eight tomorrow morning?"
            larry "For money?"
            ruby "Union scale. And there's a breakfast truck."
            larry "I turn up at eight. We're friends by lunch. By dinner I've been hit by the same cab twelve times."
        else:
            ruby "I'm going to give you a ride home in the most expensive vehicle I own."
            larry "She calls the tow truck. I ride in the cab. My suit rides on the hook."
            ruby "If you see my name in the credits, stick around. It takes a lot of people to get me home safe."
    elif person == 1:
        if result == 2:
            gloria "See the red light? It's out. This next part's just for you."
            call moment(person,2)
            larry "Somewhere in the middle of that kiss I forget I ever wanted to be on the radio."
            gloria "Come by tomorrow. Same booth. I'll bring the paper."
            larry "At four fifteen the next morning I find two cups and a folded crossword. She's left all the easy ones for me."
        elif result == 1:
            gloria "I can't see us sharing a bathroom, Larry. I can see us doing Tuesdays."
            larry "Tuesdays?"
            gloria "Four minutes on the air. Advice for the lovelorn. You explain what you'd do and I take it from there."
            larry "By Christmas we've saved two marriages and a perfectly good engagement ring."
        else:
            gloria "I promised you a ride home. There's a cab downstairs. Tell him it's on the station."
            larry "In the back seat I hear Gloria take a call from a man who's just ruined a date."
            gloria "First thing, sweetheart, hang up. You're making the meter run."
            larry "I put the cab phone down."
    elif person == 2:
        if result == 2:
            kit "I need you to close your eyes."
            larry "Again?"
            kit "This time I'm going to tell you how the trick works."
            call moment(person,2)
            larry "When I open my eyes the house is full and the curtain's still down."
            kit "Stay for the show. Afterwards I'm taking you out. I know a place where nobody knows either of us."
        elif result == 1:
            kit "There's no spark, Larry. There is, however, an opening for a man who looks good coming out of a suitcase."
            larry "We shake on it. Six weeks later we're playing Reno."
            kit "Wave to my ex. He's the pair of shoes in the front row."
        else:
            kit "For my last trick I need you to step through that little door."
            larry "I do. There's an alley, a garbage truck and a very surprised cat."
            larry "In my pocket I find my bus fare and a little card. ‘You were a wonderful audience.’"
    else:
        if result == 2:
            vesper "I was going to send you home after the stairs."
            larry "You still can."
            vesper "I'd rather do this."
            call moment(person,2)
            larry "We sit with our shoes off until the first bus makes the turn onto Linden."
            vesper "Come over Monday. Mom saved you something."
            larry "It's the sugar rose. Three coffee cups. My hand fits around hers without any practice at all."
        elif result == 1:
            vesper "I like you, Larry. I think you're going to be a very good friend."
            larry "I have a speech for this. I've given it in some of the finest parking lots in town."
            vesper "Can you drive a moving van?"
            larry "I swallow the speech. On Sunday we get the couch upstairs. On Monday there's a place for me on it."
        else:
            vesper "The elevator works on the way down. Good night, Larry."
            larry "The elevator works?"
            vesper "Both ways."
            larry "At the ground floor I find a packet of seeds in my cuff. I plant them in a coffee tin. One comes up."
    return
