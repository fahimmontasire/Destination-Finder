from tkinter import Canvas, Tk

WINDOW_WIDTH = 540
WINDOW_HEIGHT = 640


def main():
    # so basically each key is the weather answer + goal answer smashed together
    # like if someone picks hot(1) and adventure(1) the key becomes "11"
    # and the list has [country, weather there, description, fun fact]
    destinations = {
        "11": ["Iceland", "cold", "Land of fire and ice", "Iceland has no mosquitoes"],
        "12": ["Japan", "mild", "Where tradition meets calm", "Japan has over 6800 islands"],
        "13": ["France", "mild", "Art, history, and endless charm", "France is the most visited country on Earth"],
        "21": ["Thailand", "hot", "Warm jungles and golden temples", "Thailand has never been colonized"],
        "22": ["Italy", "warm", "Sun, sea, and slow living", "Italy has over 1500 lakes"],
        "23": ["Nigeria", "warm", "Vibrant music, art, and history", "Nigeria has over 500 living languages"],
        "31": ["Germany", "dry", "Castles, forests, and adventure", "Germany has over 1500 types of sausage"],
        "32": ["Poland", "mild", "Charming towns and peaceful countryside", "Poland has the largest castle in the world"],
        "33": ["Peru", "dry", "Ancient wonders and bold flavors", "Peru has over 3000 varieties of potato"],
    }

    # this one uses country name + travel style as the key
    # e.g. "Iceland" + "1" = "Iceland1" which gives solo activities
    # had to make sure every country has all 3 styles or it crashes
    activities = {
        "Iceland1": ["Hike a glacier trail alone", "Camp under the northern lights", "Explore an ice cave"],
        "Iceland2": ["Snowmobile across glaciers together", "Road trip the Golden Circle", "Snorkel between tectonic plates"],
        "Iceland3": ["Go whale watching by boat", "Visit the famous geysirs", "Swim in the Blue Lagoon"],
        "Japan1": ["Soak in a quiet mountain onsen", "Stroll through bamboo forests", "Meditate at a zen temple"],
        "Japan2": ["Explore Tokyo street food alleys", "Ride the bullet train together", "Visit a cat cafe"],
        "Japan3": ["See cherry blossoms in Kyoto", "Visit the Ghibli Museum", "Feed the deer in Nara"],
        "France1": ["Wander the Louvre at your own pace", "Sketch in a Parisian cafe", "Explore bookshops by the Seine"],
        "France2": ["Wine tasting in Bordeaux", "Picnic under the Eiffel Tower", "Tour the Palace of Versailles"],
        "France3": ["Visit Disneyland Paris", "Explore the lavender fields", "Take a river cruise together"],
        "Thailand1": ["Rock climb at Railay Beach", "Trek through northern jungles", "Dive with whale sharks"],
        "Thailand2": ["Island hop around Phi Phi", "Ride night trains across the country", "Try zip lining in Chiang Mai"],
        "Thailand3": ["Visit an elephant sanctuary", "Explore floating markets", "Relax on Koh Lanta beach"],
        "Italy1": ["Read a book by the Amalfi Coast", "Explore quiet Tuscan villages", "Enjoy gelato in a piazza"],
        "Italy2": ["Wine tour through Tuscany", "Cook pasta in a local class", "Boat ride in Venice"],
        "Italy3": ["Pizza making class in Naples", "Gondola ride in Venice", "Visit the Colosseum in Rome"],
        "Nigeria1": ["Explore the ancient Benin City walls", "Wander through local art galleries", "Visit the Nike Art Gallery"],
        "Nigeria2": ["Dance at a live Afrobeats show", "Tour the markets in Lagos", "Take a food tour together"],
        "Nigeria3": ["Visit Yankari Game Reserve", "Explore Olumo Rock together", "See the Osun Sacred Grove"],
        "Germany1": ["Hike the Black Forest trails", "Explore medieval castle ruins", "Cycle along the Rhine River"],
        "Germany2": ["Visit the famous beer gardens", "Climb the Zugspitze peak", "Explore Berlin street art"],
        "Germany3": ["Visit Neuschwanstein Castle", "Ride an alpine roller coaster", "Explore the Miniatur Wunderland"],
        "Poland1": ["Walk through old town Krakow", "Relax in the salt mine spa", "Read in a cozy milk bar cafe"],
        "Poland2": ["Float down the Dunajec River", "Explore the Tatra Mountains", "Try pierogis at every stop"],
        "Poland3": ["Hunt for the Wroclaw dwarf statues", "Explore the Malbork Castle", "Horse carriage ride in Krakow"],
        "Peru1": ["Hike the Inca Trail at sunrise", "Wander through old Cusco streets", "Sketch the Sacred Valley views"],
        "Peru2": ["Explore Machu Picchu together", "Try ceviche in Lima", "Visit the Rainbow Mountain"],
        "Peru3": ["Boat ride on Lake Titicaca", "Fly over the Nazca Lines", "Visit a llama farm in the Andes"],
    }

    # need this to turn "1" into the actual word "hot" for displaying later
    weather_labels = {"1": "hot", "2": "cold", "3": "rainy"}

    # lil compass thing for the welcome screen
    print()
    print("              N")
    print("            W + E")
    print("              S")
    print()
    print("    dream destination finder")
    print("    3 questions. 1 perfect trip.")
    print()

    valid_choices = ["1", "2", "3"]

    # question 1 - weather back home
    print("    what is the weather like back home?")
    print("      1 - hot")
    print("      2 - cold")
    print("      3 - rainy")
    weather_choice = ""
    while weather_choice not in valid_choices:
        weather_choice = input("      > ").strip()  # strip gets rid of accidental spaces
        if weather_choice not in valid_choices:
            print("      pick 1, 2, or 3")
    print()

    # question 2 - what they want
    print("    what do you want from your vacation?")
    print("      1 - adventure")
    print("      2 - relaxation")
    print("      3 - culture")
    goal_choice = ""
    while goal_choice not in valid_choices:
        goal_choice = input("      > ").strip()
        if goal_choice not in valid_choices:
            print("      pick 1, 2, or 3")
    print()

    # question 3 - this one doesnt change the country, just the activities
    print("    how are you traveling?")
    print("      1 - solo")
    print("      2 - with friends")
    print("      3 - with family")
    style_choice = ""
    while style_choice not in valid_choices:
        style_choice = input("      > ").strip()
        if style_choice not in valid_choices:
            print("      pick 1, 2, or 3")
    print()

    # mash the two choices together to make a key like "12" or "31"
    dest_key = weather_choice + goal_choice
    info = destinations[dest_key]
    country = info[0]       # country name
    dest_weather = info[1]  # what the weather is like THERE
    description = info[2]
    fun_fact = info[3]

    home_weather = weather_labels[weather_choice]

    # same idea but the key is country name + style number
    activity_key = country + style_choice
    my_activities = activities[activity_key]

    # print everything to terminal too so they can see it without the window
    print("    . . . . . . . . . . . . . . . .")
    print()
    print("    your weather  :  " + home_weather)
    print("    we picked     :  " + country + " (" + dest_weather + ")")
    print("    " + description)
    print()
    print("    fun fact: " + fun_fact)
    print()
    print("    things to do:")
    for activity in my_activities:
        print("      * " + activity)
    print()
    print("    . . . . . . . . . . . . . . . .")
    print()
    print("    >> opening your trip card now")
    print()

    draw_trip_card(home_weather, dest_weather, country, description, fun_fact, my_activities)


# draws the flag for whatever country got picked
# each flag is just rectangles and ovals which is nice
def draw_flag(canvas, country, fx, fy, fw, fh):

    if country == "Iceland":
        # blue bg, then white cross, then thinner red cross on top
        canvas.create_rectangle(fx, fy, fx + fw, fy + fh, fill="#003897", outline="")
        cx = fx + fw * 0.36  # nordic crosses sit a bit left of center apparently
        cy = fy + fh / 2
        canvas.create_rectangle(cx - 14, fy, cx + 14, fy + fh, fill="#FFFFFF", outline="")
        canvas.create_rectangle(fx, cy - 14, fx + fw, cy + 14, fill="#FFFFFF", outline="")
        canvas.create_rectangle(cx - 7, fy, cx + 7, fy + fh, fill="#D72828", outline="")
        canvas.create_rectangle(fx, cy - 7, fx + fw, cy + 7, fill="#D72828", outline="")

    elif country == "Japan":
        # easiest one, white bg and red circle
        canvas.create_rectangle(fx, fy, fx + fw, fy + fh, fill="#FFFFFF", outline="")
        cx = fx + fw / 2
        cy = fy + fh / 2
        r = fh / 3.5
        canvas.create_oval(cx - r, cy - r, cx + r, cy + r, fill="#BC002D", outline="")

    elif country == "France":
        # vertical stripes, loop goes left to right
        stripe_w = fw / 3
        colors = ["#002395", "#FFFFFF", "#ED2939"]
        for i in range(3):
            sx = fx + i * stripe_w
            canvas.create_rectangle(sx, fy, sx + stripe_w, fy + fh, fill=colors[i], outline="")

    elif country == "Thailand":
        # 5 horizontal stripes, same loop idea but going top to bottom
        stripe_h = fh / 5
        colors = ["#A51931", "#F4F5F8", "#2D2A4A", "#F4F5F8", "#A51931"]
        for i in range(5):
            sy = fy + i * stripe_h
            canvas.create_rectangle(fx, sy, fx + fw, sy + stripe_h, fill=colors[i], outline="")

    elif country == "Italy":
        stripe_w = fw / 3
        colors = ["#008C45", "#F4F5F4", "#CD212A"]
        for i in range(3):
            sx = fx + i * stripe_w
            canvas.create_rectangle(sx, fy, sx + stripe_w, fy + fh, fill=colors[i], outline="")

    elif country == "Nigeria":
        # green white green, kinda looks like italy from far away lol
        stripe_w = fw / 3
        colors = ["#008751", "#FFFFFF", "#008751"]
        for i in range(3):
            sx = fx + i * stripe_w
            canvas.create_rectangle(sx, fy, sx + stripe_w, fy + fh, fill=colors[i], outline="")

    elif country == "Germany":
        # horizontal this time, black red gold going down
        stripe_h = fh / 3
        colors = ["#000000", "#DD0000", "#FFCC00"]
        for i in range(3):
            sy = fy + i * stripe_h
            canvas.create_rectangle(fx, sy, fx + fw, sy + stripe_h, fill=colors[i], outline="")

    elif country == "Poland":
        # only 2 stripes, white on top red on bottom
        stripe_h = fh / 2
        colors = ["#FFFFFF", "#DC143C"]
        for i in range(2):
            sy = fy + i * stripe_h
            canvas.create_rectangle(fx, sy, fx + fw, sy + stripe_h, fill=colors[i], outline="")

    elif country == "Peru":
        # red white red vertical
        stripe_w = fw / 3
        colors = ["#D91023", "#FFFFFF", "#D91023"]
        for i in range(3):
            sx = fx + i * stripe_w
            canvas.create_rectangle(sx, fy, sx + stripe_w, fy + fh, fill=colors[i], outline="")

    # border around the flag so white edges dont disappear into the background
    canvas.create_rectangle(fx, fy, fx + fw, fy + fh, fill="", outline="#C8C3BC", width=1)


# the main graphics card that shows everything
def draw_trip_card(home_weather, dest_weather, country, description, fun_fact, my_activities):
    root = Tk()
    root.title("your dream destination")

    bg = "#F5F0EB"
    canvas = Canvas(root, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg=bg, highlightthickness=0)
    canvas.pack()

    canvas.create_text(WINDOW_WIDTH / 2, 30, text="dream destination finder",
                       font=("Georgia", 11), fill="#B0A89E")

    # flag goes in the top half, centered
    flag_w = 300
    flag_h = 180
    flag_x = (WINDOW_WIDTH - flag_w) / 2  # centers it
    flag_y = 60
    draw_flag(canvas, country, flag_x, flag_y, flag_w, flag_h)

    # big country name
    canvas.create_text(WINDOW_WIDTH / 2, 274, text=country.upper(),
                       font=("Georgia", 28, "bold"), fill="#2A2622")

    canvas.create_text(WINDOW_WIDTH / 2, 306, text=description,
                       font=("Georgia", 12, "italic"), fill="#8A8379")

    # shows like "hot >> cold" so they see the contrast
    contrast = home_weather + "  >>  " + dest_weather
    canvas.create_text(WINDOW_WIDTH / 2, 336, text=contrast,
                       font=("Courier", 10), fill="#B0A89E")

    # tiny line, just for looks
    canvas.create_line(245, 362, 295, 362, fill="#D5CFC8", width=1)

    canvas.create_text(WINDOW_WIDTH / 2, 388, text="fun fact",
                       font=("Georgia", 9), fill="#B0A89E")
    canvas.create_text(WINDOW_WIDTH / 2, 408, text=fun_fact,
                       font=("Trebuchet MS", 11), fill="#5A544D")

    canvas.create_line(245, 434, 295, 434, fill="#D5CFC8", width=1)

    canvas.create_text(WINDOW_WIDTH / 2, 460, text="things to do",
                       font=("Georgia", 9), fill="#B0A89E")

    # loop through activities and draw them with little dots
    # y moves down by 28 each time so they dont overlap
    y = 488
    for activity in my_activities:
        canvas.create_oval(252, y - 2, 256, y + 2, fill="#C8C3BC", outline="")
        canvas.create_text(264, y, anchor="w", text=activity,
                           font=("Trebuchet MS", 11), fill="#5A544D")
        y = y + 28

    canvas.create_text(WINDOW_WIDTH / 2, WINDOW_HEIGHT - 20,
                       text="~ bon voyage ~",
                       font=("Georgia", 9, "italic"), fill="#CEC7BF")

    root.mainloop()


if __name__ == "__main__":
    main()
