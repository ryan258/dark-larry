## IDs 4–7 share the original navigation, controls and scoring.
init 5 python:
    DATE_NAMES = DATE_NAMES * 2
    DATE_STOPS += (
        (("Coast Road", "images/weekend_0.webp", "Take the wheel", "The old map"),
         ("Beacon Point", "images/weekend_1.webp", "Run the projector", "Credit card")),
        (("The Linden Sun", "images/weekend_2.webp", "Crossword", "Sunday edition"),
         ("Swan Lake", "images/weekend_3.webp", "Letter blocks", "Rowboat")),
        (("Spin City Laundry", "images/weekend_4.webp", "The last washer", "Fold the shirts"),
         ("Orbit Roller Rink", "images/weekend_5.webp", "Couples skate", "Photo booth")),
        (("Kiln Street", "images/weekend_6.webp", "Potter's wheel", "Paint the glaze"),
         ("Palm House", "images/weekend_7.webp", "Water the peas", "Lantern walk")))
    DATE_TITLES += (
        ("The Scenic Detour","Projection Partners","Passenger Side"),
        ("Errata","A Clue on Sundays","Two Down, Forever Across"),
        ("The Spin Cycle","A Standing Reservation","No More Disappearing"),
        ("Return to Sender","The Saturday Class","A Key Under the Pot"))
    DATE_HINTS += (
        ("I spend all week watching the road. I'd like to see the ocean.", "Dad can see the screen from his room. He can't read small print."),
        ("My editor wants a little of the show in the puzzle. My callers didn't agree to that.", "One morning a week I'd like to be unreachable."),
        ("I promised we'd go somewhere nobody asks me to do a trick.", "I got a standing ovation tonight. Now I'd like to stay upright."),
        ("One pot for my own place. Mom's already got fourteen.", "I want to see what grows here if I put down roots."))
    # For compact authoring, replies below are written best, middle, worst.
    # Rotate the display order, keeping the score attached to the actual line.
    def weekend(prompt, first, *rows):
        choices = tuple((line,2-i,line,response) for i,(line,response) in enumerate(rows))
        return prompt, choices[-first:] + choices[:-first]
    DATE_BEATS += (
        (weekend("You promised to drive. Why are we doing twenty in a fifty?",1,
            ("You keep turning around for that view. Want to pull over?", "Yes. There's a whole ocean on my side of the car. Who knew?"),
            ("I'm still getting acquainted with second gear.", "Introduce it to third. They're cousins."),
            ("I'm waiting for somebody worth racing.", "He's six. Give him a chance to get the training wheels off.")),
         weekend("Dad marked this turnout in red every year. The map's coming apart.",0,
            ("Tell me what was there. I'll hold the corners.", "Two folding chairs. He'd point out where our cars went over the cliff."),
            ("I'll buy you a sleeve for it.", "Leave the coffee stain showing. That's how I know which end is north."),
            ("This shortcut saves us nine minutes.", "Those nine minutes were the date, Larry.")),
         weekend("The hospital's across the inlet. Dad's window is the one flashing a flashlight.",2,
            ("Flash back with the headlights?", "Once for yes. Twice if the nurse is coming."),
            ("Turn it up. He can probably hear it.", "So can the maternity ward. Three new critics."),
            ("Let's run the crash again and again.", "He already saw it live. Once was plenty.")),
         weekend("One blank card at the end of Dad's home movies. What do we put on it?",1,
            ("Ruby Delgado. Camera by Dad.", "He was so busy filming me he never made it into a single shot. Now he has."),
            ("To the man with the steady hand.", "His thumb's in every shot. But a very steady thumb."),
            ("Additional driving by Larry.", "You parked a car."))),
        (weekend("Four fifteen. The diner crossword has my handwriting. I make them under a pen name.",2,
            ("Show me the clue you stayed up writing.", "‘Runs without ever leaving bed.’ Five letters. River. Took me till three."),
            ("I got seven across without help.", "You did. Although I was looking for ‘opera,’ not ‘Oprah.’"),
            ("I'll call the station and tell everyone.", "Let me give you a clue. Two letters. Starts with N.")),
         weekend("The editor wants a real lonely-hearts letter for Sunday's puzzle.",0,
            ("Use mine. Dear Gloria, I miss you across a table.", "Eight letters. ‘Distance.’ You've just made the Sunday edition."),
            ("What about a fictional caller?", "I have one. I'm still working on his accent."),
            ("Use the guy with the two fiancées.", "He trusted me. Even if nobody else should.")),
         weekend("I brought the printer's spare letters. Make me something with my name.",1,
            ("I found LOG. And AIR. Care for a floating radio show?", "Six letters and you've used every one. You've been practicing."),
            ("GIRL. That leaves an A and an O.", "A for effort. O for oh dear."),
            ("How much can we get for the lead?", "Less than the deposit I left on it.")),
         weekend("The station wants me to cover Sunday mornings. We just got Sundays.",2,
            ("What would you do if nobody needed a thing from you?", "Float. About another twenty minutes. Pass me that oar."),
            ("I'll pack breakfast if you take it.", "Keep the thermos handy. I'll think about it."),
            ("I'll tell your boss you're busy.", "He already has a program director."))),
        (weekend("Opening night and the rabbit got makeup on every shirt. There's one machine left.",0,
            ("My jacket can wait. What's it like after the applause?", "Loud for about a minute. Then I can hear every quarter go in."),
            ("I have quarters and no plans.", "The two most attractive qualities in a man at this hour."),
            ("Do the disappearing trick for the attendant.", "I just took my eyelashes off. The show's over.")),
         weekend("There's an envelope from my ex in this cuff. He wants the double act back.",2,
            ("What did you miss about working with him?", "Somebody to talk to at two in the morning. Funny how that worked out."),
            ("I can fold while you read.", "Thank you. Sleeves in first, Houdini."),
            ("I'll tear it up for you.", "I can do that myself. I can even put it back together.")),
         weekend("Everybody thinks I'm graceful. These wheels have information to the contrary.",1,
            ("Take my arm. I fall to the left.", "Perfect. I go right. Between us we're a tripod."),
            ("We can stay by the rail.", "Fine. The rail's been very supportive."),
            ("Try a spin. I'll get a crowd going.", "Get a mop going. That's where I'm headed.")),
         weekend("Four pictures for a dollar. Who are we tonight?",0,
            ("Two people with soap on their sleeves.", "There's a woman in this picture I haven't seen since I started touring."),
            ("The world's least successful skating team.", "Bronze medal. Field of three."),
            ("Kit Valentine and her handsome new assistant.", "I left that act in the dryer."))),
        (weekend("Mom gave me the sugar rose. Now she's asking what I'll put on my empty sill.",1,
            ("What do you want to see when you open the curtains?", "Something outrageous. A purple pot with a gold tooth."),
            ("I could lend you my plastic fern.", "I'd kill it. Natural talent."),
            ("Let's make something for your mother.", "She just spent a week giving things away.")),
         weekend("I've made a thumbprint in the side. Can you see it?",2,
            ("Put mine beside it. Then we'll know where to hold it.", "There. A very small crime scene."),
            ("Paint a little petal around it?", "A rose. I'll give it a stem."),
            ("The gift shop sells perfect ones.", "And yet I brought you.")),
         weekend("The gardener saved a shelf for the neighborhood. My peas have the first spot.",0,
            ("Show me how much water. I'll take Wednesdays.", "Until the first shoots, just a mist. Wednesdays at six?"),
            ("I'll make a label.", "Make the letters big. Mom leaves her glasses at the bakery."),
            ("Give them the whole can. Saves trips.", "Are you trying to grow a navy?")),
         weekend("They light these for wishes. I thought I'd wish for Mom to be happy.",1,
            ("I'll light one for her. Keep yours.", "I wish I could have a home full of people I picked myself."),
            ("Let's put hers near the window.", "She'll see it from the bus."),
            ("I bet I know what you want.", "Then I wish you'd let me finish."))))
    SECOND_OPEN = (
        ("Next Sunday, Ruby hands me the keys. There's a film can in the back seat wearing a seat belt.",
         0, ("Dad wants to know if you'll wave again.", "You asked about my glove. Dad's got an answer on eight millimeter.", "Dad wants to meet the fellow who can do the jump better.")),
        ("After our crossword Gloria walks me to the newspaper office. The night editor gives her my chair.",
         3, ("My mother heard your big announcement. She's already looking at halls.", "‘Take the long way home.’ I used your weather report for a clue.", "Gerald the terrier is six down. Try to look surprised.")),
        ("Kit takes three bows, slips out the side door and leads me to a twenty-four-hour laundry.",
         3, ("The stage crew knows we're out. They think it's somewhere classier.", "I kept your little ‘yes.’ Check my pocket before you start the wash.", "That thumbs-up was perfect. Tonight I need both hands.")),
        ("Monday, after coffee, Vesper brushes crumbs off my tie and takes me to a pottery class.",
         1, ("The orchid needs a bigger home already.", "The cactus survived the bus. The seat had to be replaced.", "Our six packets came up. Mom cheated with the radiator, just like I said.")))
    SECOND_BRIDGE = (
        ("Ruby points up a spiral staircase. The county's smallest cinema has one seat, across the bay.", "We climb the lighthouse. I count the stairs twice. Once with each knee."),
        ("My crossword's in. Let's go somewhere with no phones.", "She rents a rowboat. There's a dictionary under my life jacket."),
        ("The shirts need forty minutes. Think you can stay on your feet that long?", "Across the street, Orbit rents me eight wheels and a very modest insurance policy."),
        ("They'll fire the pot overnight. Come see where I spend the hours I used to spend upstairs.", "The old glasshouse smells like rain. Someone's set a table for two."))
    SECOND_END = (
        (("Dad flashed three times. That's our signal for a tow.", "I get a ride home and a bill for mileage."),
         ("Dad wants a projectionist next Thursday. Think you could do it?", "I get my own folding chair. Every Thursday I save her one."),
         ("Dad's asking if you're coming back. I'd like to know too.", "Next Sunday Ruby sleeps all the way home. She leaves her hand in mine at every light.")),
        (("One down. A man who doesn't listen.", "She fills in all five letters before I can buy a vowel."),
         ("Want to test my clues on Fridays?", "I become the only man in town who gets Sunday's paper two days early."),
         ("I turned down the shift. Six letters, starts with S, belongs to us.", "Sunday. I write it in ink. She folds the paper around our hands.")),
        (("The laundry's ready. Let's sort out what's yours.", "I go home with three left socks and the cleanest break of my career."),
         ("Will you come to the next opening? Front row, strictly civilian.", "I learn to clap without checking my pockets."),
         ("I told him I'm staying solo. Will you be here when I come offstage?", "We put the photo strip on the mirror. In the last frame neither of us is looking at the camera.")),
        (("I think I'll walk the rest of the way alone.", "The next morning I pick up the pot. She left me the half with the drainage hole."),
         ("Come help me teach the Saturday class. You make beginners feel gifted.", "By June I can make a saucer. Vesper still has to identify it for people."),
         ("There's a spare key under the pot. Knock anyway. I like opening the door for you.", "Wednesday at six I knock. She's made two cups. Both have a place for my thumb.")))

label second_invitation:
    $ renpy.dynamic("opening","memory_step","memories")
    $ opening, memory_step, memories = SECOND_OPEN[person-4]
    show screen date_activity(person,0)
    larry "[opening]"
    call date_line(person, memories[second_memories[person][memory_step]])
    return

label second_transition:
    if person == 4 and date_answers[4][1] == 0:
        ruby "Remember those two chairs? I brought them along. You get the one that folds up without warning."
    elif person == 5 and date_answers[5][1] == 0:
        gloria "I changed the byline on your letter to ‘A Gentleman.’ First time I've had to argue with the fact checker."
    elif person == 6 and date_answers[6][1] == 2:
        kit "I wrote him back. Three lines. Took me longer to decide if ‘sincerely’ was pushing it."
    elif person == 7 and date_answers[7][0] == 1:
        vesper "The instructor says the gold tooth costs extra. I told her to give it a whole smile."
    call date_line(person,SECOND_BRIDGE[person-4][0])
    show screen date_activity(person,2)
    larry "[SECOND_BRIDGE[person-4][1]]"
    return

label second_farewell:
    if result == 2:
        call date_line(person, ("One more turn before the light comes around?", "Dance with me on the dock. The boat's had enough.", "Skates off this time. Give me your hand.", "They're playing our song. Well, the sprinklers are.")[person-4])
        call moment(person,0)
        call moment(person,1)
    call date_line(person,SECOND_END[person-4][result][0])
    if result == 2:
        call moment(person,2)
    larry "[SECOND_END[person-4][result][1]]"
    return
