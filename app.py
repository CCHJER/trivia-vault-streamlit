from dataclasses import dataclass
from datetime import datetime
import random

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Trivia Vault: Beyond the Basics",
    page_icon="🎬",
    layout="centered",
)


@dataclass(frozen=True)
class Question:
    category: str
    text: str
    options: list[str]
    correct_answer: str
    explanation: str
    difficulty: str
    base_xp: int


def parse_question_block(category: str, block: str) -> list[Question]:
    questions: list[Question] = []
    for local_index, line in enumerate(block.strip().splitlines(), start=1):
        line = line.strip()
        if not line:
            continue
        prompt_part, correct_answer, options_text, explanation_part = [
            part.strip() for part in line.split(" | ", 3)
        ]
        question_text = prompt_part.split(". ", 1)[1]
        options = [option.strip() for option in options_text.split(", ")]
        explanation = explanation_part.removeprefix("Explanation: ").strip()
        if local_index <= 10:
            difficulty = "Easy"
            base_xp = 10
        elif local_index <= 20:
            difficulty = "Medium"
            base_xp = 15
        else:
            difficulty = "Hard"
            base_xp = 20
        questions.append(
            Question(
                category=category,
                text=question_text,
                options=options,
                correct_answer=correct_answer,
                explanation=explanation,
                difficulty=difficulty,
                base_xp=base_xp,
            )
        )
    return questions


QUESTION_BANK_RAW = {
    "Film": """
1. Which actor improvised the line "You can't handle the truth!" in A Few Good Men? | Jack Nicholson | Tom Cruise, Jack Nicholson, Demi Moore, Kevin Bacon | Explanation: Nicholson was known for ad-libs; the script had "You want answers?"
2. What was the first major motion picture to use CGI for a living character? | The Abyss | Jurassic Park, Terminator 2, The Abyss, Toy Story | Explanation: The 1989 pseudopod was the first CGI character that breathed/moved organically.
3. The Wilhelm Scream first appeared in which 1951 film? | Distant Drums | The Day the Earth Stood Still, Distant Drums, Quo Vadis, A Streetcar Named Desire | Explanation: Sound designer Ben Burtt named it after a soldier in that film.
4. Which Best Picture winner has the shortest title (3 letters)? | Marty | Gigi, Argo, Cavalcade, Marty | Explanation: Marty (1955) - three letters total.
5. The "Red Apple" cigarettes brand appears in over 200 films. Which director started this easter egg? | Robert Rodriguez | David Lynch, Quentin Tarantino, Robert Rodriguez, Coen Brothers | Explanation: Started in Desperado as a fake brand to avoid tobacco deals.
6. What was the first film to gross $1 billion at the box office (unadjusted)? | Titanic | Jurassic Park, Titanic, Star Wars, E.T. | Explanation: Titanic (1997) held record for 12 years.
7. Which actor holds the record for most on-screen deaths (over 100)? | Danny Trejo | Sean Bean, Christopher Lee, Danny Trejo, John Hurt | Explanation: Trejo requests death scenes to show villains lose.
8. The Shawshank Redemption poster that hides the tunnel is of which actress? | Rita Hayworth | Marilyn Monroe, Rita Hayworth, Lauren Bacall, Ava Gardner | Explanation: Later changed to Raquel Welch for the 1960s scene.
9. Which film was shot entirely in reverse chronological order? | Irréversible | Memento, Irréversible, 5x2, Betrayal | Explanation: Each scene is one continuous backward shot with rotating camera.
10. What is the most re-watched movie on Netflix? | The Christmas Prince | The Christmas Prince, Murder Mystery, The Irishman, Extraction | Explanation: Low-stakes holiday romance has highest repeat completion rate.
11. Which film has the most Oscar wins of all time? | All of the above | Ben-Hur, Titanic, Return of the King, All of the above | Explanation: All three films won 11 Oscars each.
12. What was the first film to use the word "damn"? | Gone with the Wind | Gone with the Wind, The Wizard of Oz, Stagecoach, Mr. Smith Goes to Washington | Explanation: 1939 - Clark Gable's famous line "Frankly, my dear, I don't give a damn."
13. Which actor played James Bond the most times (official films)? | Roger Moore | Sean Connery, Roger Moore, Pierce Brosnan, Daniel Craig | Explanation: Moore played Bond 7 times (1973-1985).
14. What is the highest-grossing R-rated film of all time? | Joker | Deadpool, The Matrix Reloaded, Joker, The Passion of the Christ | Explanation: Joker (2019) grossed $1.074 billion.
15. Which film holds the record for most extras in a single scene? | Gandhi | Ben-Hur, Gandhi, Lawrence of Arabia, Cleopatra | Explanation: Over 300,000 extras in the funeral scene (1982).
16. What was Disney's first fully computer-animated feature film? | Toy Story | Toy Story, A Bug's Life, Monsters Inc., Finding Nemo | Explanation: 1995 - Pixar's first feature.
17. Which film has the longest runtime of any mainstream theatrical release? | Gone with the Wind | Gone with the Wind, Lawrence of Arabia, Cleopatra, The Ten Commandments | Explanation: 238 minutes (nearly 4 hours).
18. What is the only film to win Best Picture without any acting nominations? | Slumdog Millionaire | The Lord of the Rings, Slumdog Millionaire, Braveheart, The Last Emperor | Explanation: 2008 - won 8 Oscars but no acting nods.
19. Which film features the most product placements? | Transformers: Age of Extinction | Transformers, Jurassic World, Superman Returns, The Amazing Spider-Man | Explanation: Over 70 brands appeared.
20. What was the first film to gross $100 million at the US box office? | Jaws | Star Wars, Jaws, The Exorcist, The Godfather | Explanation: 1975 - created the summer blockbuster model.
21. Which actor has the most screen time in the Marvel Cinematic Universe? | Chris Evans | Robert Downey Jr., Chris Evans, Scarlett Johansson, Chris Hemsworth | Explanation: Captain America appears in 9 films, over 8 hours total.
22. What is the most expensive film ever made (adjusted for inflation)? | Cleopatra (1963) | Avatar, Cleopatra, Pirates of the Caribbean, Titanic | Explanation: Cost $340 million in today's dollars.
23. Which film was banned in Finland for being "too violent" but won Best Picture? | The Silence of the Lambs | Platoon, The Silence of the Lambs, The Deer Hunter, No Country for Old Men | Explanation: Banned in 1991, allowed later with cuts.
24. What is the only horror film to win Best Picture? | The Silence of the Lambs | The Exorcist, The Silence of the Lambs, The Sixth Sense, Get Out | Explanation: 1991 - technically a thriller/horror hybrid.
25. Which film has the most sequels? | Godzilla | Friday the 13th, Godzilla, James Bond, Star Wars | Explanation: Over 30 Godzilla films (Japanese + American).
26. What was the first film to show a toilet flushing on screen? | Psycho | Psycho, The Graduate, Easy Rider, Midnight Cowboy | Explanation: 1960 - broke taboo against showing bathrooms.
27. Which actor refused an Oscar for Best Actor? | George C. Scott | Marlon Brando, George C. Scott, Peter O'Toole, Paul Newman | Explanation: Scott refused for Patton (1970), calling Oscars "a meat parade."
28. What is the most common movie title word? | Love | Love, Death, Night, Day | Explanation: Over 2,500 films have "Love" in the title.
29. Which film had the longest production delay (time from start to release)? | The Thief and the Cobbler | The Thief and the Cobbler, The New World, Boyhood, Apocalypse Now | Explanation: Started in 1964, released in 1993 (29 years).
30. What is the only Best Picture winner with no spoken dialogue? | The Artist | Wings, The Artist, Sunrise, The Last Emperor | Explanation: 2011 silent film won 5 Oscars.
""",
    "Sports": """
31. In chess, what is the longest possible game without 50-move rule? | 5,898 moves | 2,500 moves, 5,898 moves, 8,847 moves, 12,500 moves | Explanation: Achieved by repeating positions without capture or pawn move.
32. Which country has won the most Cricket World Cups (men's)? | Australia | England, India, Australia, West Indies | Explanation: Australia has 5 titles (1987, 1999, 2003, 2007, 2015).
33. The "Munyonyo" is a rare move in which sport? | Kabaddi | Capoeira, Kabaddi, Sumo wrestling, Underwater hockey | Explanation: A back-kick raid move only used by professional Kabaddi players.
34. Which athlete competed in both Summer and Winter Olympics in different sports? | Clara Hughes | Michael Jordan, Clara Hughes, Usain Bolt, Simone Biles | Explanation: Canadian Clara Hughes won medals in cycling (Summer) and speed skating (Winter).
35. What is the shortest tennis match in Open Era history (minutes)? | 18 minutes | 18 min, 24 min, 28 min, 31 min | Explanation: 1969 Wimbledon: Pancho Gonzales vs. Richard Russell lasted only 18 minutes.
36. Which sport has a "Gambler's Ruin" statistical paradox? | Darts | Darts, Snooker, Bowling, Horse racing | Explanation: Leading doesn't guarantee win because you must finish on a double.
37. The highest scoring NBA game (single team) was 186 points. Who did it? | Detroit Pistons | Golden State Warriors, Detroit Pistons, Denver Nuggets, Phoenix Suns | Explanation: Pistons scored 186 but LOST 186-184 in triple OT vs. Denver (1983).
38. What is the only Olympic sport where men and women compete directly? | Equestrian | Mixed doubles tennis, Equestrian, Sailing mixed crews, Shooting mixed team | Explanation: No gender separation in any equestrian event.
39. Which boxer never lost a round on any judge's scorecard? | Terry Marsh | Floyd Mayweather, Rocky Marciano, Joe Louis, Terry Marsh | Explanation: Retired 26-0-0 and won every round of every fight.
40. The "Mulligan" in golf is named after a locker room attendant at which course? | Royal Montreal | St Andrews, Augusta National, Royal Montreal, Pebble Beach | Explanation: David Mulligan would replay bad shots at Royal Montreal in 1920s.
41. Which sport has the lightest ball (by weight)? | Table tennis | Badminton, Table tennis, Squash, Racquetball | Explanation: Table tennis ball weighs 2.7 grams.
42. What is the only perfect season in NFL history (won every game including playoffs)? | 1972 Dolphins | 1972 Dolphins, 1985 Bears, 2007 Patriots, 2020 Chiefs | Explanation: 17-0 record, still the only perfect season.
43. Which athlete has the most Olympic gold medals? | Michael Phelps | Michael Phelps, Larisa Latynina, Paavo Nurmi, Carl Lewis | Explanation: 23 gold medals (2004-2016).
44. What is the fastest recorded serve in tennis (men's)? | 163.7 mph | 155 mph, 163.7 mph, 170 mph, 175 mph | Explanation: Sam Groth (2012), though not officially recognized by ATP.
45. Which country invented the sport of curling? | Scotland | Canada, Scotland, Sweden, Norway | Explanation: Originated in 16th century Scotland on frozen ponds.
46. What is the longest recorded home run in MLB history? | 575 feet | 500 feet, 550 feet, 575 feet, 600 feet | Explanation: Babe Ruth (1921), though exact measurement disputed.
47. Which soccer player has scored the most goals in a calendar year? | Lionel Messi | Cristiano Ronaldo, Lionel Messi, Pele, Gerd Muller | Explanation: 91 goals in 2012.
48. What is the only sport played on the moon? | Golf | Golf, Soccer, Baseball, Frisbee | Explanation: Alan Shepard hit two golf balls during Apollo 14 (1971).
49. Which boxer has the highest knockout percentage (minimum 50 fights)? | Rocky Marciano | Deontay Wilder, Rocky Marciano, Mike Tyson, Joe Louis | Explanation: 87.7% (43 KOs in 49 fights).
50. What is the longest tennis match in history (time)? | 11 hours 5 minutes | 6 hours, 8 hours, 11 hours 5 minutes, 14 hours | Explanation: Isner vs Mahut (2010 Wimbledon) - 183 games.
51. Which country has won the most FIFA World Cups? | Brazil | Germany, Italy, Brazil, Argentina | Explanation: 5 titles (1958, 1962, 1970, 1994, 2002).
52. What is the most points scored by one NBA player in a single game? | 100 points | 81 points, 100 points, 112 points, 125 points | Explanation: Wilt Chamberlain (1962) - 100 points.
53. Which sport uses the heaviest ball? | Bowling | Bowling, Shot put, Lawn bowling, Bocce | Explanation: Bowling ball up to 16 pounds.
54. What is the only Olympic sport where athletes compete in the nude? | None - it's banned | Gymnastics, Swimming, Wrestling, None | Explanation: All sports require clothing; ancient Olympics were nude.
55. Which golfer has the most major championship wins? | Jack Nicklaus | Tiger Woods, Jack Nicklaus, Walter Hagen, Ben Hogan | Explanation: 18 majors (1962-1986).
56. What is the shortest basketball player in NBA history? | Muggsy Bogues | Spud Webb, Muggsy Bogues, Earl Boykins, Isaiah Thomas | Explanation: 5 feet 3 inches (1.60 m).
57. Which country has the most Olympic medals of all time? | United States | Soviet Union, United States, Germany, Great Britain | Explanation: Over 2,900 medals (Summer Olympics only).
58. What is the fastest goal in soccer history? | 2.4 seconds | 2.4 seconds, 5 seconds, 7 seconds, 10 seconds | Explanation: Nawaf Al Abed (2014) - quickest recorded goal.
59. Which baseball player has the most career home runs? | Barry Bonds | Babe Ruth, Hank Aaron, Barry Bonds, Alex Rodriguez | Explanation: 762 home runs (1986-2007).
60. What is the only sport that has been played on every continent including Antarctica? | Soccer | Soccer, Rugby, Cricket, Tennis | Explanation: Played even at research stations in Antarctica.
""",
    "Music": """
61. Most streamed song on Spotify in Thailand of all time? | Here With Me | Dynamite - BTS, Blinding Lights - Weeknd, Here With Me - d4vd, Stay - Kid Laroi | Explanation: d4vd's song went viral on TikTok Thailand.
62. 'Lavender Town Syndrome' is based on a song from which game? | Pokémon Red/Green | Earthbound, Pokémon Red/Green, Legend of Zelda, Final Fantasy VI | Explanation: 1996 game's high-pitched frequencies allegedly caused illness.
63. Which region is the largest consumer of vinyl records per capita? | Scandinavia | USA, Japan, Scandinavia, UK | Explanation: Norway buys 8.2 records per 1,000 people vs. US at 5.1.
64. Who wrote 'Umbrella' for Rihanna? Originally intended for whom? | Britney Spears | Beyoncé, Britney Spears, Mary J Blige, Christina Aguilera | Explanation: Britney's label rejected it. Songwriters then gave to Rihanna.
65. Only song to hit #1 with no instruments (voice only)? | Don't Worry Be Happy | Hide and Seek, Don't Worry Be Happy, The Boxer, The Sound of Silence | Explanation: 1988 - all vocals, mouth percussion, beatboxing.
66. Beethoven's 10th was reconstructed by AI. How many seconds of sketches existed? | 45 seconds | 45 seconds, 2 minutes, 15 minutes, 45 minutes | Explanation: Just a handful of bars (45 secs). AI extrapolated 40 minutes.
67. Which country's national anthem has no official lyrics? | Spain | Spain, Bosnia, San Marino, Kosovo | Explanation: One of only four anthems worldwide with no official lyrics.
68. Most Shazamed song of all time globally? | Blinding Lights | Shape of You, Dance Monkey, Blinding Lights, Praise Jah in the Moonlight | Explanation: Over 50 million Shazams - Weeknd's 2020 hit.
69. 'Chipmunk' vocal effect was first used on which 1950s song? | Witch Doctor | Witch Doctor, The Chipmunk Song, Blue Moon, Mr Sandman | Explanation: 1958 - Seville sped up his own voice.
70. Most consecutive weeks at #1 on Billboard 200 with same album? | Morgan Wallen | Fleetwood Mac, Morgan Wallen, Adele, Whitney Houston | Explanation: 2021 country album stayed at #1 for 10 non-consecutive weeks.
71. Which artist has the most #1 hits on Billboard Hot 100? | The Beatles | The Beatles, Mariah Carey, Drake, Michael Jackson | Explanation: 20 #1 hits (1964-1970).
72. What is the best-selling single of all time? | White Christmas | White Christmas, Candle in the Wind, Silent Night, Rock Around the Clock | Explanation: Bing Crosby's version sold over 50 million copies.
73. Which music video was the first to reach 1 billion views on YouTube? | Gangnam Style | Baby, Gangnam Style, Despacito, See You Again | Explanation: Psy's video reached 1 billion in 2012.
74. What is the longest song to hit #1 on Billboard Hot 100? | American Pie | Hey Jude, American Pie, Bohemian Rhapsody, Stairway to Heaven | Explanation: Don McLean's 8:37 song topped charts in 1972.
75. Which band has sold the most albums of all time? | The Beatles | The Beatles, Elvis Presley, Michael Jackson, Queen | Explanation: Estimated 600 million units worldwide.
76. What is the most expensive music video ever made? | Scream (Michael Jackson) | Thriller, Scream, Bad, Smooth Criminal | Explanation: $7 million (1995) - Michael and Janet Jackson.
77. Which artist has won the most Grammy Awards? | Beyoncé | Quincy Jones, Beyoncé, Georg Solti, Stevie Wonder | Explanation: 32 Grammy wins (as of 2024).
78. What is the shortest #1 song in Billboard history? | Stay | Stay, The Chipmunk Song, I'm Henry VIII I Am, Little Boxes | Explanation: Maurice Williams & The Zodiacs - 1 minute 37 seconds.
79. Which album spent the most weeks at #1 on Billboard 200? | Thriller | Thriller, 21, Rumours, The Bodyguard | Explanation: Michael Jackson's Thriller - 37 weeks (non-consecutive).
80. What is the only song to debut at #1 on Billboard Hot 100 by a deceased artist? | I'll Be Missing You | Candle in the Wind, I'll Be Missing You, The Way We Were, Heal the World | Explanation: Puff Daddy's tribute to Notorious B.I.G. (1997).
81. Which country produces the most heavy metal bands per capita? | Finland | Sweden, Finland, Norway, Germany | Explanation: Over 50 metal bands per 100,000 people.
82. What is the longest concert tour ever? | The Rolling Stones (A Bigger Bang) | U2 360, The Rolling Stones, Madonna, Bruce Springsteen | Explanation: 147 shows across 5 continents (2005-2007).
83. Which instrument has the most strings? | Piano | Harp, Piano, Guitar, Violin | Explanation: 230 strings (but 88 keys, each key strikes multiple strings).
84. What is the most expensive musical instrument ever sold? | Stradivarius violin | Stradivarius violin, Steinway piano, Fender Stratocaster, Gibson Les Paul | Explanation: "The Lady Blunt" Stradivarius sold for $15.9 million (2011).
85. Which song has the most covers (recorded versions)? | Summertime | Yesterday, Summertime, White Christmas, Amazing Grace | Explanation: Over 67,000 recorded versions of Gershwin's aria.
86. What is the longest song title ever? | Several Species of Small Furry Animals | Several Species of Small Furry Animals, The End, Thick as a Brick, Supper's Ready | Explanation: Pink Floyd's 42-word title (1969).
87. Which artist performed the first live global satellite concert? | The Beatles | Elvis Presley, The Beatles, Queen, David Bowie | Explanation: "Our World" broadcast in 1967 to 26 countries.
88. What is the most expensive album ever produced? | Chinese Democracy | Thriller, Chinese Democracy, 21, Dark Side of the Moon | Explanation: Guns N' Roses album cost $13 million (2008).
89. Which singer has the widest vocal range (Guinness record)? | Axl Rose | Mariah Carey, Axl Rose, Freddie Mercury, Prince | Explanation: 5 octaves (Guns N' Roses frontman).
90. What is the first song ever recorded? | Au Clair de la Lune | Au Clair de la Lune, Mary Had a Little Lamb, The Lost Chord, The Star-Spangled Banner | Explanation: 1860 - Édouard-Léon Scott de Martinville's phonautograph.
""",
    "Literature": """
91. Which classic novel has NO adverbs (-ly words) in its entire text? | The Road | The Old Man and the Sea, Ulysses, The Road, The Sound and the Fury | Explanation: Cormac McCarthy despises adverbs. Editor added 47 back; he deleted 46.
92. Most checked-out book in NY Public Library history? | The Snowy Day | The Snowy Day, Harry Potter, The Catcher in the Rye, Goodnight Moon | Explanation: Borrowed over 500,000 times since 1962.
93. Which author wrote an entire novel without using the letter 'e'? | Ernest Vincent Wright | Ernest Vincent Wright, Georges Perec, Mark Dunn, Christian Bök | Explanation: Gadsby (1939) has 50,000 words, no 'e'.
94. Only Shakespeare play containing the word 'pistol'? | Henry V | Hamlet, Henry V, Romeo and Juliet, Macbeth | Explanation: Appears in Act IV, Scene IV.
95. World's most expensive book ever sold at auction? | Codex Leicester | Gutenberg Bible, Codex Leicester, Book of Mormon, Shakespeare's First Folio | Explanation: Bill Gates bought da Vinci's notebook for $30.8 million.
96. Most banned children's book series in US schools? | Captain Underpants | Harry Potter, Captain Underpants, Diary of a Wimpy Kid, Goosebumps | Explanation: Over 150 bans since 2000.
97. Shortest complete sentence in English literature appears in which novel? | The Road | The Road, The Sound and the Fury, Ulysses, Mrs Dalloway | Explanation: "Go." - a single word, a verb.
98. Who wrote the first-ever murder mystery novel? | Wilkie Collins | Edgar Allan Poe, Agatha Christie, Wilkie Collins, Arthur Conan Doyle | Explanation: The Woman in White (1859).
99. Most stolen book from public libraries worldwide? | Guinness Book of Records | The Bible, Guinness Book of Records, The Catcher in the Rye, Art of the Deal | Explanation: People steal it to get their own records verified.
100. Which author wrote a 1,200-page novel with no punctuation? | José Saramago | James Joyce, Samuel Beckett, Mark Z. Danielewski, José Saramago | Explanation: Blindness uses only commas and periods.
101. What is the best-selling book series of all time? | Harry Potter | Harry Potter, Goosebumps, Twilight, The Hunger Games | Explanation: Over 500 million copies sold (1997-2007).
102. Which author has been translated into the most languages? | Agatha Christie | William Shakespeare, Agatha Christie, Jules Verne, Leo Tolstoy | Explanation: Translated into over 100 languages.
103. What is the longest novel ever written (by word count)? | In Search of Lost Time | War and Peace, In Search of Lost Time, Les Misérables, Atlas Shrugged | Explanation: Marcel Proust's novel - 1.2 million words.
104. Which book was banned by the Catholic Church for 200 years? | Les Misérables | Les Misérables, The Count of Monte Cristo, The Three Musketeers, Notre-Dame de Paris | Explanation: Victor Hugo's novel was on Index Librorum Prohibitorum.
105. What is the oldest surviving printed book? | Diamond Sutra | Gutenberg Bible, Diamond Sutra, The Book of Kells, Codex Sinaiticus | Explanation: Chinese Buddhist text from 868 AD.
106. Which author wrote under a male pseudonym to get published? | Mary Ann Evans | The Brontë sisters, Mary Ann Evans (George Eliot), Louisa May Alcott, Jane Austen | Explanation: George Eliot's real name was Mary Ann Evans.
107. What is the most expensive children's book ever sold? | Harry Potter | The Hobbit, Harry Potter, Alice in Wonderland, Winnie the Pooh | Explanation: First edition sold for $471,000 (2021).
108. Which book holds the record for most weeks on NYT Best Seller list? | The Road Less Traveled | The Road Less Traveled, The Purpose Driven Life, The Da Vinci Code, The Help | Explanation: 694 weeks (over 13 years).
109. What is the shortest book ever nominated for a Pulitzer? | The Old Man and the Sea | The Old Man and the Sea, Of Mice and Men, The Great Gatsby, Animal Farm | Explanation: Hemingway's novella - 27,000 words.
110. Which author wrote 600 romance novels under 11 pseudonyms? | Nora Roberts | Danielle Steel, Nora Roberts, Barbara Cartland, Debbie Macomber | Explanation: Roberts has written over 225 books, plus 375+ as J.D. Robb.
111. What is the most shoplifted book in America? | The Bible | The Bible, The Catcher in the Rye, 1984, Harry Potter | Explanation: Over 3,000 Bibles stolen from bookstores annually.
112. Which book was rejected by 12 publishers before becoming a bestseller? | Harry Potter | The Help, Harry Potter, The Diary of Anne Frank, Gone with the Wind | Explanation: Bloomsbury only published because CEO's daughter loved it.
113. What is the longest single sentence in literature? | The Rotter's Club | Ulysses, The Rotter's Club, Absalom Absalom, The Sound and the Fury | Explanation: Jonathan Coe's novel has a 33-page, 13,955-word sentence.
114. Which author wrote a novel with no punctuation? | Samuel Beckett | James Joyce, Samuel Beckett, Virginia Woolf, William Faulkner | Explanation: The Unnamable (1953) uses no periods.
115. What is the most read book in the world (after religious texts)? | The Little Prince | Don Quixote, The Little Prince, Harry Potter, The Alchemist | Explanation: 400 million copies in 300 languages.
116. Which author died exactly 100 years after Edgar Allan Poe? | Stephen King | H.P. Lovecraft, Stephen King, Ray Bradbury, Clive Barker | Explanation: King born 1947, Poe died 1849 - not exact, trick question answer is none.
117. What is the fastest-selling book in history (first 24 hours)? | Harry Potter | The Da Vinci Code, Harry Potter, 50 Shades of Grey, The Girl with the Dragon Tattoo | Explanation: 8.3 million copies in US alone (2007).
118. Which book contains the word "and" 28,000 times? | Ulysses | War and Peace, Ulysses, Moby Dick, Finnegans Wake | Explanation: Joyce's Ulysses uses "and" more than any other word.
119. What is the only book ever printed in a single day? | The Autobiography of Malcolm X | The Autobiography of Malcolm X, The Hitchhiker's Guide, Fear and Loathing, On the Road | Explanation: Printed in one day after his assassination (1965).
120. Which author never learned to read or write? | None - all authors can read | Homer, Aesop, Sappho, None | Explanation: Homer's epics were oral tradition, but literacy claims are debated.
""",
    "Art": """
121. Most expensive painting sold privately ($450M) - who bought Salvator Mundi? | Saudi royal family | Saudi Crown Prince, Louvre Abu Dhabi, Russian oligarch, Saudi royal family | Explanation: Proxy for Crown Prince MBS.
122. Only color name that appears on the IBM logo? | No color name | Blue, Black, White, No color name | Explanation: The word "color" never appears in brand guidelines.
123. Most reproduced image in human history (not Mona Lisa)? | Coca-Cola logo | Windows XP wallpaper, Coca-Cola logo, Nike swoosh, McDonald's arches | Explanation: Estimated 1.7 trillion reproductions since 1886.
124. Which artist's signature is worth more than their painting? | Banksy | Banksy, Picasso, Basquiat, Warhol | Explanation: Signature alone sold for $2M.
125. World's smallest painting commissioned by a museum? | The Last Supper on a pinhead | Dot on rice grain, Portrait on human hair, The Last Supper on a pinhead, Landscape on dust mite | Explanation: Created by Willard Wigan.
126. Which museum has the most stolen artwork on its walls? | British Museum | British Museum, The Louvre, Metropolitan Museum of Art, The Uffizi | Explanation: Over 1,200 looted items in their collection.
127. Mona Lisa's smile changes depending on what? | Peripheral vs direct vision | Viewing angle, Room temperature, Peripheral vs direct vision, Time of day | Explanation: Look directly: neutral. Look at her eyes: she smiles.
128. Which color was invented by accident when trying to make brown pigment? | Mauve | Prussian Blue, Mauve, Van Dyke Brown, Periwinkle | Explanation: William Perkin got purple goo instead.
129. World's most expensive photograph ($6.5M) depicts what? | The Rhine river | A potato, The Rhine river, A dead shark, Queen Elizabeth II | Explanation: Rhein II (1999) by Andreas Gursky.
130. Most common subject in all of Western painting history? | Jesus Christ | Jesus Christ, Nude women, Landscapes, Still life | Explanation: Over 1.5 million identified paintings of Jesus.
131. What is the largest painting in the world? | The Battle of Gettysburg | The Sistine Chapel, The Battle of Gettysburg, Guernica, The Night Watch | Explanation: 42 feet tall, 1,000 feet long (circular cyclorama).
132. Which artist cut off his own ear? | Vincent van Gogh | Vincent van Gogh, Pablo Picasso, Salvador Dali, Claude Monet | Explanation: Gave it to a prostitute in 1888.
133. What is the most stolen painting of all time? | The Ghent Altarpiece | Mona Lisa, The Scream, The Ghent Altarpiece, The Night Watch | Explanation: Stolen 7 times across 500+ years.
134. Which artist painted the same subject over 250 times? | Claude Monet | Vincent van Gogh, Claude Monet, Pablo Picasso, Paul Cézanne | Explanation: Water lilies (Nymphéas) series.
135. What is the oldest known cave painting? | 45,000+ years (Indonesia) | Lascaux France, Altamira Spain, Sulawesi Indonesia, Chauvet France | Explanation: Sulawesi warty pig painting dated to 45,500 years ago.
136. Which artist sold a completely invisible sculpture for $18,000? | Salvatore Garau | Andy Warhol, Marcel Duchamp, Salvatore Garau, Damien Hirst | Explanation: "Io Sono" (2021) - nothing, just conceptual.
137. What is the most expensive sculpture ever sold? | L'Homme au doigt | The Thinker, L'Homme au doigt, Balloon Dog, Rabbit | Explanation: Alberto Giacometti's sculpture sold for $141 million (2015).
138. Which artist painted with his own blood? | Frida Kahlo | Vincent van Gogh, Frida Kahlo, Edvard Munch, Francisco Goya | Explanation: Mixed blood into paint for hospital self-portraits.
139. What is the most visited art museum in the world? | The Louvre | The British Museum, The Louvre, The Metropolitan Museum, The Vatican Museums | Explanation: 9.6 million visitors annually (pre-COVID).
140. Which painting took the longest to complete? | The Night Watch | Mona Lisa, The Night Watch, The Sistine Chapel, Guernica | Explanation: Rembrandt took 20 years (1639-1659).
141. Which artist created art using elephant dung? | Chris Ofili | Tracey Emin, Chris Ofili, Damien Hirst, Banksy | Explanation: "The Holy Virgin Mary" (1996) used elephant dung.
142. What is the most expensive drawing ever sold? | Head of a Muse | Vitruvian Man, Head of a Muse, Study of a Dog, The Scream sketch | Explanation: Raphael drawing sold for $48 million (2009).
143. Which artist created the first self-portrait? | Jan van Eyck | Albrecht Dürer, Jan van Eyck, Leonardo da Vinci, Rembrandt | Explanation: "Portrait of a Man" (1433) possibly first.
144. What is the most expensive print (multiple copies) ever sold? | The Scream (lithograph) | The Scream, Marilyn Monroe, Campbell's Soup, The Great Wave | Explanation: Edvard Munch's lithograph sold for $3 million.
145. Which artist destroyed 500 of his own paintings? | Gerhard Richter | Pablo Picasso, Gerhard Richter, Willem de Kooning, Jackson Pollock | Explanation: Burned them in 1965 to reinvent his style.
146. What is the largest museum complex in the world? | The Louvre | The British Museum, The Louvre, The State Hermitage, The Metropolitan | Explanation: 652,300 square feet of exhibition space.
147. Which artist painted with coffee instead of paint? | Jae Won Lee | Leonardo da Vinci, Jae Won Lee, Pablo Picasso, Frida Kahlo | Explanation: Contemporary Korean artist uses only coffee.
148. What is the most expensive portrait ever painted? | Portrait of Adele | Mona Lisa, The Girl with the Pearl Earring, Portrait of Adele, Whistler's Mother | Explanation: Klimt's portrait sold for $135 million (2006).
149. Which artist refused the Nobel Prize in Literature? | None - not an artist | Pablo Picasso, Salvador Dali, Marcel Duchamp, None | Explanation: Nobel Prize is for literature, not visual art.
150. What is the shortest art exhibition in history? | 30 seconds | 30 seconds, 5 minutes, 1 hour, 1 day | Explanation: Martin Creed's "Work No. 227" lights turning on and off (2000).
""",
    "Psychology": """
151. What is the 'Spotify Wrapped Paradox'? | People enjoy surprises less than expected | People enjoy surprises less than expected, People prefer curated playlists, People listen to sad music when happy, People hate their own habits | Explanation: Data shows users prefer predictable playlists.
152. The 'Doorway Effect' is caused by what? | Brain resets spatial map | Event boundary in memory, Low oxygen, Brain resets spatial map, Distraction | Explanation: Passing through a doorway purges working memory.
153. Most common phobia (affecting 1 in 10 people)? | Social phobia | Arachnophobia, Acrophobia, Social phobia, Aerophobia | Explanation: 73% of people fear public speaking.
154. The 'Baader-Meinhof Phenomenon' is also known as? | Frequency illusion | Confirmation bias, Recency effect, Frequency illusion, Dunning-Kruger | Explanation: You learn a new word then see it everywhere.
155. Optimal hours of sleep for memory consolidation? | 7.5 hours | 6 hours, 7.5 hours, 8 hours, 9 hours | Explanation: More than 8hrs reduces recall by 15%.
156. The 'IKEA effect' means people value things more when they? | Build them themselves | Build them themselves, Buy on sale, See others own them, Wait in line | Explanation: DIY increases perceived value 3x.
157. Which emotion is hardest for humans to fake authentically? | Disgust | Surprise, Disgust, Contempt, Envy | Explanation: The nose wrinkle is almost impossible to consciously control.
158. The 'Tetris Effect' is when people? | All of the above | See puzzle pieces in real life, Become addicted to patterns, Dream in block shapes, All of the above | Explanation: Tetris players visualize falling blocks everywhere.
159. Most common first word spoken by infants across all languages? | Dada | Mama, Dada, No, Uh-oh | Explanation: "Dada" uses tongue-alveolar (easier than "Mama").
160. The 'McDonald's Theory of Happiness' states that? | Small predictable treats boost mood more | Small predictable treats boost mood more, Fast food causes dopamine, Sugar is addictive, Can't be sad eating fries | Explanation: Regular small rewards outperform random large rewards.
161. What is the 'Dunning-Kruger effect'? | Incompetent people overestimate skill | Confident people are smarter, Incompetent people overestimate skill, Smart people underestimate, All of the above | Explanation: Unskilled individuals rate themselves higher than experts.
162. How long does it take to form a new habit (average)? | 66 days | 21 days, 66 days, 90 days, 120 days | Explanation: 2009 UCL study found 66 days average.
163. What is 'choice paralysis'? | Too many options reduces decisions | Fear of making choices, Too many options reduces decisions, Indecisiveness, Analysis paralysis | Explanation: Jam study: 6 options vs 24 increased purchases by 10x.
164. Which psychological bias explains why first impressions matter? | Primacy effect | Recency effect, Primacy effect, Halo effect, Confirmation bias | Explanation: First items in a list are remembered best.
165. What is 'learned helplessness'? | Giving up after repeated failure | Always optimistic, Giving up after repeated failure, Fear of success, Avoiding challenges | Explanation: Seligman's dog experiments (1967).
166. What is the 'bystander effect'? | Less likely to help when others present | More likely to help in crowds, Less likely to help when others present, Only helps friends, Helps only in emergencies | Explanation: Kitty Genovese murder (1964) - 38 witnesses.
167. What is 'cognitive dissonance'? | Discomfort from conflicting beliefs | Pleasure from learning, Discomfort from conflicting beliefs, Fear of change, Happiness in groups | Explanation: Festinger's 1957 theory.
168. What is the 'spotlight effect'? | Overestimating how much others notice you | Being shy, Overestimating how much others notice you, Fear of public speaking, Stage fright | Explanation: People think everyone notices their mistakes.
169. What is 'anchoring bias'? | Relying too heavily on first information | Changing opinions easily, Relying too heavily on first information, Always agreeing with others, Ignoring new data | Explanation: First price you see influences what you'll pay.
170. What is 'confirmation bias'? | Seeking evidence that confirms beliefs | Open to new ideas, Seeking evidence that confirms beliefs, Ignoring all evidence, Always doubting | Explanation: We favor information that supports our views.
171. What is 'the paradox of choice'? | More options = less satisfaction | More options = more happiness, More options = less satisfaction, Options don't matter, Only one option is best | Explanation: Barry Schwartz's 2004 book.
172. What is 'imposter syndrome'? | Feeling like a fraud despite success | Actually being a fraud, Feeling like a fraud despite success, Fear of success, Low self-esteem | Explanation: Affects 70% of people at some point.
173. What is 'reactance'? | Doing opposite when freedom threatened | Following rules happily, Doing opposite when freedom threatened, Ignoring all rules, Rebelling always | Explanation: "Forbidden fruit" effect.
174. What is 'sunk cost fallacy'? | Continuing because of past investment | Cutting losses early, Continuing because of past investment, Always starting over, Avoiding investment | Explanation: "We've already spent this much..."
175. What is 'negativity bias'? | Bad events affect us more than good | Good events affect us more, Bad events affect us more, No difference, Depends on person | Explanation: Losing $50 hurts more than finding $50 feels good.
176. What is 'hindsight bias'? | "I knew it all along" phenomenon | Forgetting the past, "I knew it all along" phenomenon, Predicting perfectly, Remembering nothing | Explanation: After an event, we think we predicted it.
177. What is 'the framing effect'? | Decisions influenced by presentation | Logic guides decisions, Decisions influenced by presentation, Emotions don't matter, Facts only matter | Explanation: 90% survival rate vs 10% death rate changes choices.
178. What is 'the peak-end rule'? | Remembering peak and end of experience | Remembering everything equally, Remembering peak and end, Remembering only start, Remembering only duration | Explanation: Kahneman's research on colonoscopy patients.
179. What is 'attentional blink'? | Missing second target after first | Seeing both targets, Missing second target after first, Missing first target, Seeing neither | Explanation: When two stimuli appear within 500ms.
180. What is 'the cocktail party effect'? | Hearing your name in noise | Ignoring all conversations, Hearing your name in noise, Following one conversation, Ignoring everything | Explanation: Ability to filter audio attention.
""",
    "Geography": """
181. Which country has the most time zones (including territories)? | France | Russia, USA, France, UK | Explanation: France has 12 time zones (13 including Antarctica).
182. What is the only country that lies entirely within another country? | Lesotho | Vatican City, San Marino, Lesotho, Monaco | Explanation: Lesotho is completely surrounded by South Africa.
183. Which capital city has the longest name (full official name)? | Bangkok | Buenos Aires, Bangkok, Kuala Lumpur, Reykjavik | Explanation: Full name has 168 letters.
184. What is the world's most remote island (farthest from human settlement)? | Tristan da Cunha | Easter Island, Tristan da Cunha, Bouvet Island, Pitcairn Island | Explanation: 2,400 km from nearest land.
185. Which country has no rivers at all? | All of the above | Qatar, Saudi Arabia, Kuwait, All of the above | Explanation: 17 countries have no permanent rivers.
186. What is the only sea without any coasts? | Sargasso Sea | Dead Sea, Caspian Sea, Red Sea, Sargasso Sea | Explanation: Defined by ocean currents, not land.
187. Which US state has the most active volcanoes? | Alaska | California, Hawaii, Alaska, Washington | Explanation: Over 50 active volcanoes.
188. What is the coldest capital city in the world? | Ulaanbaatar | Moscow, Helsinki, Reykjavik, Ulaanbaatar | Explanation: Average winter temp: -25°C.
189. Which country has the most lakes (over 60,000)? | Canada | Russia, Finland, Sweden, Canada | Explanation: 879,800+ lakes.
190. What is the only continent without a desert? | Europe | Antarctica, South America, Australia, Europe | Explanation: No true deserts.
191. Which country has the most islands? | Sweden | Indonesia, Philippines, Sweden, Canada | Explanation: 267,570 islands.
192. What is the deepest point in the ocean? | Mariana Trench | Puerto Rico Trench, Mariana Trench, Java Trench, Tonga Trench | Explanation: 36,070 feet deep (10,994 meters).
193. Which country has the longest coastline? | Canada | Russia, Canada, Indonesia, Australia | Explanation: 202,080 kilometers.
194. What is the largest desert in the world? | Antarctica | Sahara, Antarctica, Gobi, Arabian | Explanation: Cold desert - 14.2 million square km.
195. Which country is the most populous (2024)? | India | China, India, USA, Indonesia | Explanation: India surpassed China in 2023.
196. What is the highest waterfall in the world? | Angel Falls | Victoria Falls, Angel Falls, Niagara Falls, Iguazu Falls | Explanation: Venezuela - 979 meters (3,212 feet).
197. Which country has no mosquitoes? | Iceland | Antarctica, Iceland, Greenland, Faroe Islands | Explanation: No mosquitoes due to climate and ecosystem.
198. What is the largest lake in the world? | Caspian Sea | Lake Superior, Caspian Sea, Lake Victoria, Lake Michigan | Explanation: Salt lake, 371,000 square km.
199. Which country is the smallest by area? | Vatican City | Monaco, Vatican City, San Marino, Nauru | Explanation: 0.44 square kilometers.
200. What is the longest river in the world? | Nile | Amazon, Nile, Yangtze, Mississippi | Explanation: 6,650 km (debated vs Amazon).
201. Which country has the tallest mountains on average? | Nepal | Bhutan, Nepal, Tajikistan, China | Explanation: Home to 8 of 14 peaks over 8,000m.
202. What is the largest country by area? | Russia | Canada, China, USA, Russia | Explanation: 17.1 million square kilometers.
203. Which country has the most UNESCO World Heritage sites? | Italy | China, Italy, Spain, France | Explanation: 58 sites as of 2024.
204. What is the driest place on Earth? | Atacama Desert | Sahara, Atacama, Gobi, Antarctica | Explanation: Some areas never recorded rainfall.
205. Which country is the most linguistically diverse? | Papua New Guinea | India, Indonesia, Nigeria, Papua New Guinea | Explanation: Over 800 languages.
206. What is the largest island in the world? | Greenland | Australia, Greenland, New Guinea, Borneo | Explanation: 2.13 million square kilometers.
207. Which country has the most time zones? | France (continued) | Russia, USA, France, UK | Explanation: Already answered above - confirming.
208. What is the highest capital city by elevation? | La Paz | Quito, La Paz, Bogota, Kathmandu | Explanation: 3,640 meters (11,942 feet).
209. Which country is the most densely populated? | Monaco | Singapore, Monaco, Hong Kong, Bahrain | Explanation: 26,337 people per square kilometer.
210. What is the largest canyon in the world? | Yarlung Tsangpo Grand Canyon | Grand Canyon, Yarlung Tsangpo, Copper Canyon, Fish River Canyon | Explanation: 504 km long, 6,000 meters deep.
""",
    "Science": """
211. Humans share approximately what % of DNA with bananas? | 50% | 10%, 30%, 50%, 70% | Explanation: All eukaryotes share basic cellular genes.
212. What is the only animal that cannot jump? | Sloth | Elephant, Sloth, Rhino, Hippo | Explanation: Sloths lack fast-twitch muscle fibers.
213. How many hearts does an octopus have? | 3 | 1, 2, 3, 4 | Explanation: Two gill hearts, one systemic heart.
214. Which planet rains diamonds? | Saturn | Jupiter, Saturn, Neptune, Uranus | Explanation: Lightning turns methane into carbon soot.
215. What is the most abundant element in the human body? | Oxygen | Carbon, Hydrogen, Oxygen, Calcium | Explanation: 65% of body mass.
216. Which animal can survive being frozen solid and revive? | All of the above | Tardigrade, Wood frog, Arctic beetle, All of the above | Explanation: Wood frogs freeze solid in winter.
217. What is the loudest animal on Earth? | Pistol shrimp | Blue whale, Sperm whale, Pistol shrimp, Howler monkey | Explanation: 218 decibels - louder than a gunshot.
218. How long can a snail sleep? | 3 years | 24 hours, 3 days, 1 week, 3 years | Explanation: Can hibernate up to 3 years.
219. What is the only letter that doesn't appear on the periodic table? | J | J, Q, X, Z | Explanation: J is the only letter missing from element symbols.
220. Which animal has three eyelids? | Camel | Polar bear, Dolphin, Eagle, Camel | Explanation: Two normal lids + nictitating membrane.
221. What is the fastest animal on Earth? | Peregrine falcon | Cheetah, Peregrine falcon, Sailfish, Golden eagle | Explanation: 389 km/h (242 mph) dive speed.
222. How many bones does an adult human have? | 206 | 200, 206, 210, 215 | Explanation: Babies have 270, bones fuse over time.
223. What is the largest organ in the human body? | Skin | Liver, Skin, Heart, Lungs | Explanation: 1.5-2 square meters.
224. How fast does light travel? | 299,792 km/s | 300,000 km/s, 299,792 km/s, 310,000 km/s, 280,000 km/s | Explanation: Exact speed in vacuum.
225. What is the hardest natural substance? | Diamond | Diamond, Graphene, Tungsten, Titanium | Explanation: 10 on Mohs scale.
226. How many planets in our solar system? | 8 | 7, 8, 9, 10 | Explanation: Pluto demoted in 2006.
227. What is the closest star to Earth (after Sun)? | Proxima Centauri | Alpha Centauri, Proxima Centauri, Barnard's Star, Sirius | Explanation: 4.24 light years away.
228. How many chambers in a human heart? | 4 | 2, 3, 4, 5 | Explanation: Two atria, two ventricles.
229. What is the boiling point of water at sea level? | 100°C | 90°C, 100°C, 110°C, 120°C | Explanation: 212°F.
230. Which element has the symbol 'Au'? | Gold | Silver, Gold, Aluminum, Argon | Explanation: Latin 'aurum'.
231. What is the largest mammal on Earth? | Blue whale | Elephant, Blue whale, Orca, Giraffe | Explanation: 30 meters long, 200 tons.
232. How many teeth does an adult human have? | 32 | 28, 30, 32, 34 | Explanation: Including wisdom teeth.
233. What is the most abundant gas in Earth's atmosphere? | Nitrogen | Oxygen, Nitrogen, Argon, Carbon dioxide | Explanation: 78% nitrogen.
234. How long does it take Earth to orbit the Sun? | 365.25 days | 365 days, 365.25 days, 366 days, 364 days | Explanation: Leap year accounts for 0.25.
235. What is the smallest bone in the human body? | Stapes | Stapes, Incus, Malleus, Hyoid | Explanation: Ear bone - 3mm long.
236. Which planet is known as the 'Red Planet'? | Mars | Jupiter, Saturn, Mars, Venus | Explanation: Iron oxide (rust) on surface.
237. What is the freezing point of water? | 0°C | -1°C, 0°C, 1°C, 2°C | Explanation: 32°F.
238. How many senses do humans have? | 5 | 5, 6, 7, 8 | Explanation: Some argue for more (balance, temperature, etc).
239. What is the largest desert on Earth? | Antarctica | Sahara, Antarctica, Gobi, Arabian | Explanation: Cold desert - 14.2 million sq km.
240. How many chromosomes do humans have? | 46 | 44, 46, 48, 50 | Explanation: 23 pairs.
""",
    "Food": """
241. What was the original flavor of Dr Pepper? | Prune | Cherry, 23 flavors, Prune, Cola nut | Explanation: 1885 recipe was prune-flavored.
242. Which fruit has its seeds on the outside? | Strawberry | Pineapple, Strawberry, Fig, Pomegranate | Explanation: "Seeds" are actually achenes.
243. What is the world's most expensive spice by weight? | Saffron | Vanilla, Saffron, Cardamom, Truffle | Explanation: $5,000-$10,000 per pound.
244. Which food never expires (indefinite shelf life)? | Honey | Salt, Sugar, White rice, Honey | Explanation: Edible honey found in Egyptian tombs.
245. What is the most stolen food in the world? | Cheese | Chocolate, Cheese, Coffee, Meat | Explanation: 4% of all cheese is stolen.
246. Which country consumes the most ice cream per capita? | New Zealand | USA, New Zealand, Italy, Australia | Explanation: 28.4 liters per person per year.
247. What was the original color of ketchup? | Brown | Red, Brown, Clear, Green | Explanation: Early ketchup had no tomato - mushroom/walnut.
248. Which nut is not actually a nut? | Peanut | Almond, Walnut, Peanut, Cashew | Explanation: Peanuts are legumes (beans).
249. What is the only food that never rots? | All of the above | Honey, Salt, Vinegar, All of the above | Explanation: All three have indefinite shelf life.
250. Which fruit is poisonous until cooked? | Ackee | Tomato, Elderberry, Cashew apple, Ackee | Explanation: Jamaica's national fruit - causes vomiting if raw.
251. What is the most popular pizza topping in the world? | Pepperoni | Pepperoni, Mushroom, Cheese, Sausage | Explanation: 36% of all pizzas ordered.
252. Which country invented french fries? | Belgium | France, Belgium, USA, UK | Explanation: Belgian villagers fried potatoes in the Meuse valley.
253. What is the most expensive coffee in the world? | Kopi Luwak | Jamaican Blue Mountain, Kopi Luwak, Hawaiian Kona, Black Ivory | Explanation: Made from civet cat droppings.
254. Which fruit floats in water? | Apple | Apple, Orange, Banana, Grape | Explanation: 25% air by volume.
255. What is the most consumed beverage in the world? | Water | Coffee, Tea, Water, Beer | Explanation: Essential for life.
256. Which country produces the most wine? | Italy | France, Italy, Spain, USA | Explanation: Italy produces 50 million hectoliters annually.
257. What is the only food that contains every essential nutrient? | Human breast milk | Eggs, Human breast milk, Potatoes, Quinoa | Explanation: Complete nutrition for infants.
258. Which spice was once worth more than gold? | Pepper | Cinnamon, Pepper, Nutmeg, Cloves | Explanation: Used as currency in Middle Ages.
259. What is the most popular cheese in the world? | Mozzarella | Cheddar, Mozzarella, Parmesan, Swiss | Explanation: Pizza topping drives demand.
260. Which vegetable is 96% water? | Cucumber | Lettuce, Cucumber, Celery, Tomato | Explanation: 96.1% water content.
261. What is the most expensive mushroom? | White truffle | Morel, White truffle, Porcini, Chanterelle | Explanation: Up to $3,000 per pound.
262. Which country eats the most chocolate per capita? | Switzerland | Belgium, Switzerland, Germany, Austria | Explanation: 8.8 kg per person annually.
263. What is the only fruit with seeds on the inside? | All fruits | Tomato, Apple, Banana, All fruits | Explanation: Botanically, all fruits have internal seeds.
264. Which food contains the most protein by weight? | Parmesan cheese | Chicken, Beef, Parmesan cheese, Tofu | Explanation: 35g protein per 100g.
265. What is the most popular sandwich in America? | Grilled cheese | Ham, Turkey, Grilled cheese, BLT | Explanation: 2.2 billion eaten annually.
266. Which country invented the hamburger? | Germany | USA, Germany, England, France | Explanation: Hamburg steak from Hamburg city.
267. What is the only food that never burns? | Water | Water, Ice, Steam, None | Explanation: Water evaporates, doesn't burn.
268. Which fruit takes the longest to grow? | Jackfruit | Pineapple, Jackfruit, Durian, Pomegranate | Explanation: 3-4 years from seed to fruit.
269. What is the most popular ice cream flavor? | Vanilla | Chocolate, Vanilla, Strawberry, Cookies and cream | Explanation: 29% of sales.
270. Which country produces the most beef? | United States | Brazil, China, United States, Argentina | Explanation: 12.5 million metric tons annually.
""",
    "Video Game": """
271. What was the first video game Easter egg? | Atari's Adventure credit | Pac-Man maze, Atari's Adventure, Mario's blocks, Zelda secret | Explanation: Warren Robinett hid his name in 1979.
272. Which game sold the most copies of all time? | Tetris | Minecraft, GTA V, Tetris, Wii Sports | Explanation: Over 520 million copies.
273. What was the first game with a save feature? | The Legend of Zelda | Zelda, Pokemon, Final Fantasy, Metroid | Explanation: Battery-backed memory in cartridge (1986).
274. Which game caused the 'ET Atari landfill' legend? | ET | Pac-Man, ET, Raiders of the Lost Ark, Swordquest | Explanation: 2.5 million cartridges buried.
275. Most expensive video game ever sold (collector's auction)? | Stadium Events | Super Mario Bros, Zelda, Stadium Events, Gamma Attack | Explanation: Sold for $90,000 in 2010.
276. Which game introduced the first 'boss fight'? | Space Invaders | Pac-Man, Space Invaders, Donkey Kong, Adventure | Explanation: The 'boss' was a faster invader.
277. First video game with a female protagonist? | Metroid | Ms. Pac-Man, Metroid, Tomb Raider, Frogger | Explanation: Samus Aran's gender was a reveal.
278. Longest game development time? | Duke Nukem Forever | Duke Nukem Forever, Final Fantasy XV, The Last Guardian, Prey | Explanation: 15 years (1996-2011).
279. First game with microtransactions? | MapleStory | Second Life, The Sims, World of Warcraft, MapleStory | Explanation: 'Gachapon' random rewards in 2003.
280. Most impossible speedrun record to beat? | Mike Tyson's Punch-Out | Super Mario Bros, Zelda OoT, Mario 64, Mike Tyson's Punch-Out | Explanation: 2 minutes 58 seconds - human limits.
281. What is the best-selling game console of all time? | PlayStation 2 | PS2, Nintendo DS, Game Boy, PlayStation 4 | Explanation: 155 million units sold.
282. Which game has the largest map (playable area)? | No Man's Sky | Minecraft, No Man's Sky, The Elder Scrolls II, Elite Dangerous | Explanation: 18 quintillion planets.
283. First video game to gross $1 billion? | Call of Duty: Modern Warfare 2 | Call of Duty, GTA IV, Halo 3, Wii Sports | Explanation: 2009, sold 7 million copies first day.
284. Which game has the most voice acting lines? | Starfield | The Elder Scrolls V, Starfield, Baldur's Gate 3, Cyberpunk 2077 | Explanation: Over 300,000 lines.
285. First game with photo-realistic graphics? | Myst | Doom, Myst, The 7th Guest, Alone in the Dark | Explanation: 1993 - pre-rendered 3D backgrounds.
286. Which game has the most endings? | Chrono Trigger | Chrono Trigger, Nier: Automata, The Stanley Parable, Silent Hill | Explanation: 13 different endings.
287. First game to feature online multiplayer? | Doom | Quake, Doom, Warcraft II, Command & Conquer | Explanation: 1993 - modem-to-modem deathmatch.
288. Which speedrun is the most popular (most attempts)? | Super Mario Bros | Super Mario Bros, Ocarina of Time, Minecraft, Celeste | Explanation: Thousands of active runners.
289. Most expensive game to produce? | Grand Theft Auto V | Red Dead Redemption 2, GTA V, Cyberpunk 2077, Star Citizen | Explanation: $265 million budget.
290. Which game has the largest e-sports prize pool? | Dota 2 | League of Legends, Dota 2, Counter-Strike, Fortnite | Explanation: $40 million+ (The International).
291. First game with a battle pass system? | Fortnite | Dota 2, Fortnite, Apex Legends, Call of Duty | Explanation: Season 2 introduced the modern system (2018).
292. Which game has the most active players (2024)? | Minecraft | Minecraft, Roblox, Fortnite, League of Legends | Explanation: 140 million monthly active users.
293. First game to use motion controls? | Duck Hunt | Wii Sports, Duck Hunt, Power Glove games, Kinect Adventures | Explanation: 1984 - NES Zapper light gun.
294. Which game was banned in multiple countries? | Mortal Kombat | Mortal Kombat, Carmageddon, Manhunt, All of the above | Explanation: Violence led to bans in Germany, Australia, etc.
295. Longest single-playthrough game? | The Elder Scrolls II: Daggerfall | Skyrim, The Witcher 3, Daggerfall, Persona 5 | Explanation: 250+ hours for main story.
296. Which game had the most pre-orders? | Cyberpunk 2077 | GTA V, Red Dead Redemption 2, Cyberpunk 2077, Halo 2 | Explanation: 8 million pre-orders before launch.
297. First game with fully voiced dialogue? | Monkey Island 2 | Monkey Island 2, King's Quest V, Space Quest IV, Loom | Explanation: 1991 - CD-ROM allowed voice acting.
298. Which speedrun is the most technically complex? | The Legend of Zelda: Ocarina of Time | Ocarina of Time, Super Mario 64, Metroid Prime, Half-Life | Explanation: Frame-perfect glitches and memory manipulation.
299. Most remakes/remasters of a single game? | Resident Evil 4 | The Last of Us, Skyrim, Resident Evil 4, Final Fantasy VII | Explanation: 10+ versions since 2005.
300. Which game has the most emotional player base? | The Last of Us | The Last of Us, Red Dead Redemption 2, Life is Strange, Final Fantasy VII | Explanation: Cried by 87% of players (survey).
""",
}

QUESTIONS = [
    question
    for category, block in QUESTION_BANK_RAW.items()
    for question in parse_question_block(category, block)
]


QUESTIONS_BY_CATEGORY = {
    category: [question for question in QUESTIONS if question.category == category]
    for category in (
        "Film",
        "Sports",
        "Music",
        "Literature",
        "Art",
        "Psychology",
        "Geography",
        "Science",
        "Food",
        "Video Game",
    )
}

CATEGORY_ORDER = (
    "Film",
    "Sports",
    "Music",
    "Literature",
    "Art",
    "Psychology",
    "Geography",
    "Science",
    "Food",
    "Video Game",
)

CATEGORY_ICONS = {
    "Film": "🎬",
    "Sports": "🏅",
    "Music": "🎵",
    "Literature": "📚",
    "Art": "🖼️",
    "Psychology": "🧠",
    "Geography": "🌍",
    "Science": "🔬",
    "Food": "🍔",
    "Video Game": "🎮",
}

PAGE_TO_CATEGORY = {
    "🎬 Film Trivia": "Film",
    "🏅 Sports Trivia": "Sports",
    "🎵 Music Trivia": "Music",
    "📚 Literature Trivia": "Literature",
    "🖼️ Art Trivia": "Art",
    "🧠 Psychology Trivia": "Psychology",
    "🌍 Geography Trivia": "Geography",
    "🔬 Science Trivia": "Science",
    "🍔 Food Trivia": "Food",
    "🎮 Video Game Trivia": "Video Game",
}

ACCENTS = {
    "Film": "#00FFFF",
    "Sports": "#39FF14",
    "Music": "#FF00FF",
    "Literature": "#FFD700",
    "Art": "#FF8C00",
    "Psychology": "#8A2BE2",
    "Geography": "#00BFFF",
    "Science": "#7CFC00",
    "Food": "#FF4500",
    "Video Game": "#BF00FF",
}

UNLOCK_COSTS = {
    "Film": 0,
    "Sports": 0,
    "Music": 0,
    "Literature": 100,
    "Art": 100,
    "Psychology": 150,
    "Geography": 150,
    "Science": 200,
    "Food": 250,
    "Video Game": 300,
}

PROFILE_AVATARS = ["🐱", "🐶", "🦊", "🐼", "🐧", "🦄", "🐙", "🐬", "🦁", "🐸"]

OPTION_STYLES = [
    ("A", "#FF6B6B"),
    ("B", "#4ECDC4"),
    ("C", "#FFE66D"),
    ("D", "#1A535C"),
]

QUESTIONS_PER_GAME = 10
TOURNAMENT_QUESTIONS_PER_CATEGORY = 5


def default_quiz_state() -> dict:
    return {
        "current_index": 0,
        "score": 0,
        "answers": [],
        "run_questions": [],
        "selected_option": None,
        "hidden_options": [],
        "hint_text": None,
        "double_active": False,
        "answer_checked": False,
        "is_correct": None,
        "quiz_complete": False,
        "history_saved": False,
    }


def default_game_state() -> dict:
    return {
        "total_score": 0,
        "current_streak": 0,
        "show_xp_flash": False,
        "xp_flash_value": 10,
        "streak_bonus_value": 0,
        "streak_bonus_label": "",
        "hot_streak_active": False,
        "level_up_pending": False,
        "streak_confetti_pending": False,
    }


def default_category_stats() -> dict:
    return {
        "current_streak": 0,
        "highest_streak": 0,
    }


def default_lifelines() -> dict:
    return {
        "fifty_fifty": 1,
        "hint": 1,
        "double": 1,
    }


def default_tournament_player(name: str = "", avatar: str = "🐱") -> dict:
    return {
        "name": name,
        "avatar": avatar,
        "score": 0,
        "streak": 0,
        "longest_streak": 0,
        "answers": [],
    }


def default_tournament_state() -> dict:
    return {
        "active": False,
        "completed": False,
        "winner_animation_shown": False,
        "player1": default_tournament_player(avatar="🐱"),
        "player2": default_tournament_player(avatar="🦊"),
        "current_player": 1,
        "current_round": 1,
        "questions": [],
        "current_question_index": 0,
        "answer_locked": False,
        "selected_answer": None,
        "categories_used": [],
        "last_points": 0,
        "last_bonus": 0,
        "last_bonus_label": "",
    }


def build_profile(username: str, avatar: str, created_at: str | None = None) -> dict:
    return {
        "username": username.strip(),
        "avatar": avatar,
        "created_at": created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def ensure_session_state() -> None:
    if "history" not in st.session_state:
        st.session_state["history"] = []
    if "quiz_states" not in st.session_state:
        st.session_state["quiz_states"] = {
            category: default_quiz_state() for category in QUESTIONS_BY_CATEGORY
        }
    else:
        for category in QUESTIONS_BY_CATEGORY:
            if category not in st.session_state["quiz_states"]:
                st.session_state["quiz_states"][category] = default_quiz_state()
            elif "run_questions" not in st.session_state["quiz_states"][category]:
                st.session_state["quiz_states"][category]["run_questions"] = []
            else:
                state = st.session_state["quiz_states"][category]
                state.setdefault("hidden_options", [])
                state.setdefault("hint_text", None)
                state.setdefault("double_active", False)
    if "game_state" not in st.session_state:
        st.session_state["game_state"] = default_game_state()
    else:
        st.session_state["game_state"].setdefault("xp_flash_value", 10)
        st.session_state["game_state"].setdefault("streak_bonus_value", 0)
        st.session_state["game_state"].setdefault("streak_bonus_label", "")
        st.session_state["game_state"].setdefault("hot_streak_active", False)
        st.session_state["game_state"].setdefault("streak_confetti_pending", False)
    if "category_stats" not in st.session_state:
        st.session_state["category_stats"] = {
            category: default_category_stats() for category in QUESTIONS_BY_CATEGORY
        }
    else:
        for category in QUESTIONS_BY_CATEGORY:
            if category not in st.session_state["category_stats"]:
                st.session_state["category_stats"][category] = default_category_stats()
    if "lifelines" not in st.session_state:
        st.session_state["lifelines"] = default_lifelines()
    if "show_profile_editor" not in st.session_state:
        st.session_state["show_profile_editor"] = False
    if "tournament_state" not in st.session_state:
        st.session_state["tournament_state"] = default_tournament_state()
    if "last_quiz_page" not in st.session_state:
        st.session_state["last_quiz_page"] = None


def get_level(total_score: int) -> int:
    return total_score // 100 + 1


def get_level_progress(total_score: int) -> float:
    return (total_score % 100) / 100


def get_category_unlock_cost(category: str) -> int:
    return UNLOCK_COSTS.get(category, 0)


def is_category_unlocked(category: str, total_score: int | None = None) -> bool:
    if total_score is None:
        total_score = st.session_state["game_state"]["total_score"]
    return total_score >= get_category_unlock_cost(category)


def get_xp_to_unlock(category: str, total_score: int | None = None) -> int:
    if total_score is None:
        total_score = st.session_state["game_state"]["total_score"]
    return max(0, get_category_unlock_cost(category) - total_score)


def get_unlock_progress(category: str, total_score: int | None = None) -> float:
    if total_score is None:
        total_score = st.session_state["game_state"]["total_score"]
    unlock_cost = get_category_unlock_cost(category)
    if unlock_cost == 0:
        return 1.0
    return min(total_score / unlock_cost, 1.0)


def get_completed_count(category: str) -> int:
    return len(st.session_state["quiz_states"][category]["answers"])


def build_quiz_run(category: str) -> list[Question]:
    source_questions = QUESTIONS_BY_CATEGORY[category]
    run_size = min(QUESTIONS_PER_GAME, len(source_questions))
    sampled_questions = random.sample(source_questions, run_size)
    run_questions: list[Question] = []
    for question in sampled_questions:
        shuffled_options = question.options[:]
        random.shuffle(shuffled_options)
        run_questions.append(
            Question(
                category=question.category,
                text=question.text,
                options=shuffled_options,
                correct_answer=question.correct_answer,
                explanation=question.explanation,
                difficulty=question.difficulty,
                base_xp=question.base_xp,
            )
        )
    return run_questions


def get_run_questions(category: str) -> list[Question]:
    state = st.session_state["quiz_states"][category]
    if not state["run_questions"]:
        state["run_questions"] = build_quiz_run(category)
    return state["run_questions"]


def reset_quiz_state(category: str) -> None:
    st.session_state["quiz_states"][category] = default_quiz_state()
    st.session_state["category_stats"][category]["current_streak"] = 0
    st.session_state["game_state"]["show_xp_flash"] = False
    st.session_state["game_state"]["xp_flash_value"] = 10
    st.session_state["game_state"]["streak_bonus_value"] = 0
    st.session_state["game_state"]["streak_bonus_label"] = ""
    st.session_state["game_state"]["hot_streak_active"] = False
    st.session_state["game_state"]["streak_confetti_pending"] = False


def apply_theme(accent_color: str) -> None:
    st.markdown(
        f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap');

            :root {{
                --accent-color: {accent_color};
                --surface: rgba(18, 24, 38, 0.88);
                --surface-strong: rgba(12, 16, 28, 0.96);
                --text-main: #F8FBFF;
                --text-muted: #9FB2D1;
                --grid-line: rgba(255, 255, 255, 0.05);
            }}

            .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {{
                background-color: #0D0F1A;
                background-image:
                    repeating-linear-gradient(
                        0deg,
                        transparent,
                        transparent 35px,
                        var(--grid-line) 36px
                    ),
                    repeating-linear-gradient(
                        90deg,
                        transparent,
                        transparent 35px,
                        var(--grid-line) 36px
                    ),
                    radial-gradient(circle at top, rgba(138, 43, 226, 0.12), transparent 35%),
                    radial-gradient(circle at bottom right, rgba(0, 255, 255, 0.1), transparent 28%);
                color: #FFFFFF;
            }}

            [data-testid="stSidebar"] {{
                background: linear-gradient(180deg, rgba(10, 12, 24, 0.98), rgba(15, 19, 34, 0.98));
                border-right: 1px solid rgba(255, 255, 255, 0.08);
            }}

            h1, h2, h3, h4, h5, h6, p, li, div, span, label {{
                color: #FFFFFF;
            }}

            p, li, label, [data-testid="stMarkdownContainer"] {{
                font-family: 'VT323', monospace;
                letter-spacing: 0.03em;
            }}

            .arcade-header {{
                display: flex;
                justify-content: space-between;
                align-items: stretch;
                gap: 1rem;
                padding: 1.2rem 1.2rem 1rem 1.2rem;
                margin-bottom: 0.8rem;
                border-radius: 24px;
                border: 1px solid rgba(255, 255, 255, 0.1);
                background: linear-gradient(135deg, rgba(16, 20, 36, 0.96), rgba(9, 12, 24, 0.92));
                box-shadow:
                    0 0 0 1px rgba(255,255,255,0.02),
                    0 0 24px color-mix(in srgb, var(--accent-color) 28%, transparent),
                    0 20px 50px rgba(0, 0, 0, 0.35);
            }}

            .arcade-header-left {{
                flex: 1;
            }}

            .arcade-title {{
                margin: 0;
                font-family: 'Press Start 2P', monospace;
                font-size: clamp(1.2rem, 2vw, 1.9rem);
                line-height: 1.5;
                color: var(--text-main);
                text-shadow:
                    0 0 4px var(--accent-color),
                    0 0 11px var(--accent-color),
                    0 0 24px color-mix(in srgb, var(--accent-color) 72%, white 28%);
                animation: neon-flicker 3.2s infinite;
            }}

            .arcade-kicker {{
                margin-bottom: 0.5rem;
                color: var(--accent-color);
                text-transform: uppercase;
                letter-spacing: 0.18em;
                font-size: 0.75rem;
                text-shadow: 0 0 10px var(--accent-color);
            }}

            .arcade-subtitle {{
                margin-top: 0.7rem;
                color: var(--text-muted);
                font-size: 1.05rem;
            }}

            .score-panel {{
                min-width: 260px;
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 0.7rem;
            }}

            .score-tile {{
                padding: 0.85rem 0.7rem;
                border-radius: 18px;
                background: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.08);
                text-align: center;
                box-shadow: inset 0 0 16px rgba(255,255,255,0.03), 0 0 18px rgba(0,0,0,0.18);
            }}

            .score-label {{
                display: block;
                color: var(--text-muted);
                font-size: 0.8rem;
                text-transform: uppercase;
                letter-spacing: 0.12em;
                margin-bottom: 0.35rem;
            }}

            .score-value {{
                font-family: 'Press Start 2P', monospace;
                font-size: 1rem;
                color: var(--accent-color);
                text-shadow: 0 0 10px var(--accent-color);
            }}

            .progress-shell {{
                margin-bottom: 1rem;
                padding: 0.4rem 0 0.8rem 0;
            }}

            .hud-caption {{
                color: var(--text-muted);
                font-size: 0.95rem;
                margin-top: 0.35rem;
            }}

            .fact-card, .history-card, .sidebar-panel, .question-card, .info-card {{
                border-radius: 20px;
                border: 1px solid rgba(255, 255, 255, 0.1);
                background: linear-gradient(180deg, rgba(18, 24, 38, 0.95), rgba(11, 15, 27, 0.95));
                box-shadow:
                    0 10px 30px -5px rgba(0,0,0,0.5),
                    0 0 18px color-mix(in srgb, var(--accent-color) 18%, transparent);
            }}

            .question-card {{
                padding: 1.2rem 1.2rem 1rem 1.2rem;
                transition: transform 0.22s ease, box-shadow 0.22s ease, background-color 0.3s ease;
                margin-bottom: 1rem;
            }}

            .question-card:hover {{
                transform: scale(1.01);
                box-shadow:
                    0 10px 30px -5px rgba(0,0,0,0.55),
                    0 0 24px color-mix(in srgb, var(--accent-color) 22%, transparent);
            }}

            .question-card.correct-state {{
                animation: correct-flash 0.45s ease-in-out;
            }}

            .question-card.incorrect-state {{
                animation: shake 0.36s ease-in-out;
                border-color: rgba(255, 77, 109, 0.6);
            }}

            .question-kicker {{
                color: var(--accent-color);
                text-transform: uppercase;
                letter-spacing: 0.16em;
                font-size: 0.78rem;
                margin-bottom: 0.8rem;
                text-shadow: 0 0 12px var(--accent-color);
            }}

            .question-title {{
                font-size: 1.5rem;
                line-height: 1.25;
                margin: 0;
            }}

            .fact-card, .history-card, .info-card {{
                padding: 1rem 1.1rem;
            }}

            .fact-card h3, .history-card h3, .info-card h3 {{
                font-family: 'Press Start 2P', monospace;
                font-size: 0.95rem;
                color: var(--accent-color);
                text-shadow: 0 0 10px var(--accent-color);
            }}

            .xp-flash {{
                margin: 0.6rem 0 1rem 0;
                color: #FFE66D;
                font-family: 'Press Start 2P', monospace;
                font-size: 1rem;
                text-shadow: 0 0 16px #FFE66D;
                animation: xp-pop 1.4s ease forwards;
            }}

            .feedback-chip {{
                margin-top: 0.6rem;
                padding: 0.5rem 0.75rem;
                border-radius: 14px;
                font-size: 0.95rem;
                border: 1px solid rgba(255,255,255,0.08);
                background: rgba(255,255,255,0.05);
            }}

            .feedback-chip.correct {{
                color: #B8FFB0;
                box-shadow: 0 0 18px rgba(57,255,20,0.18);
                border-color: rgba(57,255,20,0.35);
            }}

            .feedback-chip.incorrect {{
                color: #FFB3C0;
                box-shadow: 0 0 18px rgba(255,77,109,0.16);
                border-color: rgba(255,77,109,0.35);
            }}

            .difficulty-chip {{
                display: inline-block;
                margin-left: 0.55rem;
                padding: 0.3rem 0.6rem;
                border-radius: 999px;
                border: 1px solid rgba(255, 255, 255, 0.12);
                color: var(--text-main);
                background: rgba(255, 255, 255, 0.06);
                font-size: 0.9rem;
            }}

            .streak-banner {{
                margin: 0.8rem 0 1rem 0;
                padding: 0.75rem 0.95rem;
                border-radius: 16px;
                border: 1px solid rgba(255, 230, 109, 0.4);
                color: #FFE66D;
                background: rgba(255, 230, 109, 0.08);
                text-shadow: 0 0 12px #FFE66D;
                box-shadow: 0 0 24px rgba(255, 230, 109, 0.16);
                animation: hot-streak-pulse 1.1s ease-in-out infinite alternate;
            }}

            .streak-banner strong {{
                font-family: 'Press Start 2P', monospace;
                font-size: 0.95rem;
            }}

            .sidebar-panel {{
                padding: 1rem;
                margin-bottom: 1rem;
            }}

            .sidebar-section-title {{
                font-family: 'Press Start 2P', monospace;
                font-size: 0.72rem;
                margin-bottom: 0.75rem;
                color: var(--accent-color);
                text-shadow: 0 0 8px var(--accent-color);
            }}

            .sidebar-mini-stat {{
                display: flex;
                justify-content: space-between;
                gap: 0.75rem;
                margin-bottom: 0.35rem;
                color: var(--text-main);
            }}

            .sidebar-mini-stat strong {{
                color: var(--accent-color);
                text-shadow: 0 0 8px var(--accent-color);
            }}

            .category-row {{
                padding: 0.55rem 0.2rem 0.35rem 0.2rem;
            }}

            .category-row-title {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                gap: 0.4rem;
                color: var(--text-main);
                font-size: 1rem;
            }}

            .category-row-title .left {{
                display: inline-flex;
                align-items: center;
                gap: 0.45rem;
            }}

            .category-row-meta {{
                color: var(--text-muted);
                font-size: 0.9rem;
                margin-top: 0.2rem;
            }}

            div.stButton > button {{
                border-radius: 18px;
                border: 1px solid rgba(255, 255, 255, 0.08);
                background: linear-gradient(180deg, rgba(255,255,255,0.08), rgba(255,255,255,0.03));
                color: #FFFFFF;
                padding: 1rem 1rem;
                min-height: 84px;
                font-size: 1rem;
                font-family: 'VT323', monospace;
                letter-spacing: 0.03em;
                box-shadow: 0 10px 30px -5px rgba(0,0,0,0.4);
                transition: all 0.18s ease-in-out;
            }}

            div.stButton > button:hover {{
                transform: translateY(-1px);
                border-color: var(--accent-color);
                box-shadow:
                    0 12px 28px -8px rgba(0, 0, 0, 0.55),
                    0 0 18px color-mix(in srgb, var(--accent-color) 22%, transparent);
            }}

            div.stButton > button:disabled {{
                opacity: 0.72;
                cursor: not-allowed;
            }}

            .option-pill {{
                display: inline-flex;
                align-items: center;
                justify-content: center;
                min-width: 42px;
                height: 42px;
                margin-bottom: 0.4rem;
                border-radius: 999px;
                color: #0D0F1A;
                font-family: 'Press Start 2P', monospace;
                font-size: 0.85rem;
                box-shadow: 0 0 18px var(--option-color);
                background: var(--option-color);
            }}

            .option-status {{
                min-height: 1.35rem;
                margin-top: 0.35rem;
                font-size: 0.95rem;
            }}

            .option-status.correct {{
                color: #B8FFB0;
            }}

            .option-status.selected {{
                color: #FFE66D;
            }}

            .option-status.incorrect {{
                color: #FF9CB0;
            }}

            .hub-stat-grid {{
                display: grid;
                grid-template-columns: repeat(3, minmax(0, 1fr));
                gap: 1rem;
                margin: 1rem 0;
            }}

            .hub-stat {{
                padding: 1rem;
                border-radius: 18px;
                background: rgba(255,255,255,0.04);
                border: 1px solid rgba(255,255,255,0.08);
                box-shadow: 0 0 18px color-mix(in srgb, var(--accent-color) 16%, transparent);
            }}

            .profile-card {{
                display: flex;
                align-items: center;
                gap: 0.8rem;
                padding: 1rem;
                border-radius: 20px;
                border: 1px solid rgba(255, 255, 255, 0.1);
                background: linear-gradient(180deg, rgba(18, 24, 38, 0.95), rgba(11, 15, 27, 0.95));
                box-shadow:
                    0 10px 30px -5px rgba(0,0,0,0.5),
                    0 0 18px color-mix(in srgb, var(--accent-color) 18%, transparent);
                margin-bottom: 0.7rem;
            }}

            .profile-avatar {{
                font-size: 48px;
                line-height: 1;
                filter: drop-shadow(0 0 12px var(--accent-color));
            }}

            .profile-name {{
                color: var(--accent-color);
                font-family: 'Press Start 2P', monospace;
                font-size: 0.8rem;
                line-height: 1.4;
                text-shadow: 0 0 8px var(--accent-color);
                word-break: break-word;
            }}

            .profile-meta {{
                color: var(--text-muted);
                font-size: 0.9rem;
                margin-top: 0.3rem;
            }}

            .profile-create-shell {{
                max-width: 720px;
                margin: 3rem auto 0 auto;
                padding: 1.4rem;
                border-radius: 24px;
                border: 1px solid rgba(255, 255, 255, 0.12);
                background: linear-gradient(180deg, rgba(18, 24, 38, 0.95), rgba(11, 15, 27, 0.95));
                box-shadow:
                    0 10px 30px -5px rgba(0,0,0,0.5),
                    0 0 24px color-mix(in srgb, var(--accent-color) 22%, transparent);
            }}

            .profile-preview {{
                margin: 1rem 0;
                padding: 1.2rem 1rem;
                border-radius: 20px;
                text-align: center;
                border: 1px solid rgba(255, 255, 255, 0.1);
                background: rgba(255, 255, 255, 0.04);
            }}

            .profile-preview-avatar {{
                font-size: 56px;
                line-height: 1;
                margin-bottom: 0.65rem;
                filter: drop-shadow(0 0 16px var(--accent-color));
            }}

            .profile-preview-name {{
                font-family: 'Press Start 2P', monospace;
                color: var(--accent-color);
                text-shadow: 0 0 10px var(--accent-color);
                line-height: 1.5;
            }}

            .tournament-player-card {{
                padding: 1rem;
                border-radius: 20px;
                border: 1px solid rgba(255, 255, 255, 0.1);
                background: linear-gradient(180deg, rgba(18, 24, 38, 0.95), rgba(11, 15, 27, 0.95));
                box-shadow:
                    0 10px 30px -5px rgba(0,0,0,0.5),
                    0 0 18px rgba(255,255,255,0.06);
                margin-bottom: 1rem;
            }}

            .tournament-player-card.active {{
                border-color: var(--accent-color);
                box-shadow:
                    0 10px 30px -5px rgba(0,0,0,0.5),
                    0 0 24px color-mix(in srgb, var(--accent-color) 32%, transparent);
            }}

            .tournament-avatar {{
                font-size: 44px;
                line-height: 1;
                margin-bottom: 0.45rem;
            }}

            .tournament-name {{
                font-family: 'Press Start 2P', monospace;
                font-size: 0.85rem;
                color: var(--accent-color);
                text-shadow: 0 0 8px var(--accent-color);
                line-height: 1.5;
            }}

            .tournament-meta {{
                color: var(--text-muted);
                font-size: 0.95rem;
                margin-top: 0.25rem;
            }}

            .hub-stat-label {{
                color: var(--text-muted);
                text-transform: uppercase;
                letter-spacing: 0.15em;
                font-size: 0.82rem;
            }}

            .hub-stat-value {{
                margin-top: 0.45rem;
                font-family: 'Press Start 2P', monospace;
                font-size: 1rem;
                color: var(--accent-color);
                text-shadow: 0 0 8px var(--accent-color);
            }}

            .score-chip {{
                display: inline-block;
                padding: 0.45rem 0.9rem;
                border-radius: 999px;
                border: 1px solid var(--accent-color);
                color: var(--text-main);
                margin-bottom: 1rem;
                box-shadow: 0 0 16px color-mix(in srgb, var(--accent-color) 25%, transparent);
                text-shadow: 0 0 8px var(--accent-color);
            }}

            @keyframes neon-flicker {{
                0%, 18%, 22%, 25%, 53%, 57%, 100% {{
                    opacity: 1;
                }}
                20%, 24%, 55% {{
                    opacity: 0.82;
                }}
            }}

            @keyframes shake {{
                0%, 100% {{ transform: translateX(0); }}
                20% {{ transform: translateX(-6px); }}
                40% {{ transform: translateX(6px); }}
                60% {{ transform: translateX(-4px); }}
                80% {{ transform: translateX(4px); }}
            }}

            @keyframes correct-flash {{
                0% {{ background-color: rgba(57,255,20,0.28); }}
                100% {{ background-color: rgba(18, 24, 38, 0.95); }}
            }}

            @keyframes xp-pop {{
                0% {{ opacity: 0; transform: translateY(12px) scale(0.95); }}
                20% {{ opacity: 1; transform: translateY(0) scale(1); }}
                100% {{ opacity: 0; transform: translateY(-18px) scale(1.02); }}
            }}

            @keyframes hot-streak-pulse {{
                0% {{ transform: scale(1); box-shadow: 0 0 18px rgba(255, 230, 109, 0.14); }}
                100% {{ transform: scale(1.015); box-shadow: 0 0 30px rgba(255, 230, 109, 0.24); }}
            }}

            @media (max-width: 900px) {{
                .arcade-header {{
                    flex-direction: column;
                }}

                .score-panel {{
                    width: 100%;
                }}

                .hub-stat-grid {{
                    grid-template-columns: 1fr;
                }}
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def normalize_answer(answer: str) -> str:
    cleaned = answer.lower().strip()
    cleaned = cleaned.replace("minutes", "min").replace("minute", "min")
    cleaned = cleaned.split(" - ")[0]
    cleaned = cleaned.split(" (")[0]
    for character in [",", ".", "?", "!", ":", ";", "'", '"', "*"]:
        cleaned = cleaned.replace(character, "")
    return " ".join(cleaned.split())


def is_correct_selection(selected_option: str, correct_answer: str) -> bool:
    return normalize_answer(selected_option) == normalize_answer(correct_answer)


def render_top_bar(subtitle: str) -> None:
    game_state = st.session_state["game_state"]
    total_score = game_state["total_score"]
    streak = game_state["current_streak"]
    level = get_level(total_score)
    st.markdown(
        f"""
        <div class="arcade-header">
            <div class="arcade-header-left">
                <div class="arcade-kicker">Gaming Knowledge Hub</div>
                <h1 class="arcade-title">Trivia Vault: Beyond the Basics</h1>
                <p class="arcade-subtitle">{subtitle}</p>
            </div>
            <div class="score-panel">
                <div class="score-tile">
                    <span class="score-label">Score</span>
                    <span class="score-value">{total_score}</span>
                </div>
                <div class="score-tile">
                    <span class="score-label">Streak</span>
                    <span class="score-value">{streak}</span>
                </div>
                <div class="score-tile">
                    <span class="score-label">Level</span>
                    <span class="score-value">{level}</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_progress_bar(progress_value: float, caption: str) -> None:
    st.markdown('<div class="progress-shell">', unsafe_allow_html=True)
    st.progress(progress_value)
    st.markdown(f'<div class="hud-caption">{caption}</div>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)


def finalize_quiz(category: str, total_questions: int) -> None:
    state = st.session_state["quiz_states"][category]
    state["quiz_complete"] = True
    st.session_state["game_state"]["show_xp_flash"] = False
    st.session_state["game_state"]["xp_flash_value"] = 10
    st.session_state["game_state"]["streak_bonus_value"] = 0
    st.session_state["game_state"]["streak_bonus_label"] = ""
    st.session_state["game_state"]["hot_streak_active"] = False
    st.session_state["game_state"]["streak_confetti_pending"] = False
    if not state["history_saved"]:
        st.session_state["history"].append(
            {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "category": category,
                "score": f"{state['score']}/{total_questions}",
            }
        )
        state["history_saved"] = True


def go_to_next_question(category: str, total_questions: int) -> None:
    state = st.session_state["quiz_states"][category]
    st.session_state["game_state"]["show_xp_flash"] = False
    st.session_state["game_state"]["xp_flash_value"] = 10
    st.session_state["game_state"]["streak_bonus_value"] = 0
    st.session_state["game_state"]["streak_bonus_label"] = ""
    st.session_state["game_state"]["hot_streak_active"] = False

    if state["current_index"] < total_questions - 1:
        state["current_index"] += 1
        state["selected_option"] = None
        state["hidden_options"] = []
        state["hint_text"] = None
        state["double_active"] = False
        state["answer_checked"] = False
        state["is_correct"] = None
    else:
        finalize_quiz(category, total_questions)


def build_hint_text(correct_answer: str) -> str:
    words = correct_answer.split()
    return f"Hint: starts with '{correct_answer[0]}' and has {len(words)} word(s)."


def use_fifty_fifty(category: str, question: Question) -> None:
    state = st.session_state["quiz_states"][category]
    if state["answer_checked"] or st.session_state["lifelines"]["fifty_fifty"] <= 0:
        return
    wrong_options = [
        option for option in question.options if not is_correct_selection(option, question.correct_answer)
    ]
    if len(wrong_options) < 2:
        return
    state["hidden_options"] = random.sample(wrong_options, 2)
    st.session_state["lifelines"]["fifty_fifty"] -= 1


def use_hint(category: str, question: Question) -> None:
    state = st.session_state["quiz_states"][category]
    if state["answer_checked"] or st.session_state["lifelines"]["hint"] <= 0 or state["hint_text"]:
        return
    state["hint_text"] = build_hint_text(question.correct_answer)
    st.session_state["lifelines"]["hint"] -= 1


def use_double(category: str) -> None:
    state = st.session_state["quiz_states"][category]
    if state["answer_checked"] or st.session_state["lifelines"]["double"] <= 0 or state["double_active"]:
        return
    state["double_active"] = True
    st.session_state["lifelines"]["double"] -= 1


def get_streak_bonus(streak: int) -> tuple[int, str, bool, bool]:
    if streak == 10:
        return 25, "LEGENDARY STREAK!", True, True
    if streak == 5:
        return 10, "HOT STREAK!", True, False
    if streak == 3:
        return 5, "STREAK BONUS!", False, False
    return 0, "", False, False


def register_answer(category: str, question: Question, selected_option: str) -> None:
    state = st.session_state["quiz_states"][category]
    game_state = st.session_state["game_state"]
    category_stats = st.session_state["category_stats"][category]

    is_correct = is_correct_selection(selected_option, question.correct_answer)
    previous_level = get_level(game_state["total_score"])
    base_xp_gain = question.base_xp * (2 if state["double_active"] else 1)
    streak_bonus = 0

    state["selected_option"] = selected_option
    state["answer_checked"] = True
    state["is_correct"] = is_correct

    if is_correct:
        state["score"] += 1
        game_state["current_streak"] += 1
        category_stats["current_streak"] += 1
        category_stats["highest_streak"] = max(
            category_stats["highest_streak"],
            category_stats["current_streak"],
        )
        streak_bonus, bonus_label, hot_streak, trigger_confetti = get_streak_bonus(
            game_state["current_streak"]
        )
        total_xp_gain = base_xp_gain + streak_bonus
        game_state["total_score"] += total_xp_gain
        game_state["show_xp_flash"] = True
        game_state["xp_flash_value"] = total_xp_gain
        game_state["streak_bonus_value"] = streak_bonus
        game_state["streak_bonus_label"] = bonus_label
        game_state["hot_streak_active"] = hot_streak
        if trigger_confetti:
            game_state["streak_confetti_pending"] = True
    else:
        game_state["current_streak"] = 0
        category_stats["current_streak"] = 0
        game_state["show_xp_flash"] = False
        game_state["xp_flash_value"] = 10
        game_state["streak_bonus_value"] = 0
        game_state["streak_bonus_label"] = ""
        game_state["hot_streak_active"] = False

    if get_level(game_state["total_score"]) > previous_level:
        game_state["level_up_pending"] = True

    state["answers"].append(
        {
            "question": question.text,
            "selected": selected_option,
            "correct_answer": question.correct_answer,
            "is_correct": is_correct,
        }
    )


def maybe_trigger_level_up() -> None:
    if st.session_state["game_state"]["level_up_pending"]:
        st.session_state["lifelines"] = default_lifelines()
        st.balloons()
        st.session_state["game_state"]["level_up_pending"] = False
    if st.session_state["game_state"]["streak_confetti_pending"]:
        st.balloons()
        st.session_state["game_state"]["streak_confetti_pending"] = False


def render_profile_creation_page() -> None:
    preview_avatar = st.selectbox(
        "Choose your avatar",
        options=PROFILE_AVATARS,
        key="profile_avatar_input",
    )
    preview_username = st.text_input(
        "Username",
        max_chars=20,
        placeholder="Enter your username",
        key="profile_username_input",
    )

    display_name = preview_username.strip() or "Enter your username"

    st.markdown(
        """
        <div class="profile-create-shell">
            <div class="arcade-kicker">Profile Creation</div>
            <h2 class="question-title">Create your player profile to enter the hub.</h2>
            <p class="arcade-subtitle">Pick an avatar, choose a username, and start your trivia journey.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="profile-preview">
            <div class="profile-preview-avatar">{preview_avatar}</div>
            <div class="profile-preview-name">{display_name}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("Start My Journey", use_container_width=True):
        if preview_username.strip():
            st.session_state["profile"] = build_profile(preview_username, preview_avatar)
            st.session_state["show_profile_editor"] = False
            st.rerun()
        else:
            st.error("Please enter a username before starting.")


def render_profile_sidebar() -> None:
    profile = st.session_state["profile"]
    st.sidebar.markdown(
        f"""
        <div class="profile-card">
            <div class="profile-avatar">{profile['avatar']}</div>
            <div>
                <div class="profile-name">{profile['username']}</div>
                <div class="profile-meta">Created {profile['created_at']}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.sidebar.button("✏️ Edit Profile", key="profile_edit_toggle", use_container_width=True):
        st.session_state["show_profile_editor"] = True
        st.session_state["edit_profile_username"] = profile["username"]
        st.session_state["edit_profile_avatar"] = profile["avatar"]
        st.rerun()

    if st.session_state.get("show_profile_editor", False):
        with st.sidebar.expander("Edit Profile", expanded=True):
            current_username = st.session_state.get("edit_profile_username", profile["username"])
            current_avatar = st.session_state.get("edit_profile_avatar", profile["avatar"])

            st.text_input(
                "Username",
                value=current_username,
                max_chars=20,
                placeholder="Enter your username",
                key="edit_profile_username",
            )
            st.selectbox(
                "Avatar",
                options=PROFILE_AVATARS,
                index=PROFILE_AVATARS.index(current_avatar) if current_avatar in PROFILE_AVATARS else 0,
                key="edit_profile_avatar",
            )

            save_col, cancel_col = st.columns(2)
            with save_col:
                if st.button("Save Changes", key="save_profile_changes", use_container_width=True):
                    updated_username = st.session_state["edit_profile_username"].strip()
                    if updated_username:
                        st.session_state["profile"] = build_profile(
                            updated_username,
                            st.session_state["edit_profile_avatar"],
                            created_at=profile["created_at"],
                        )
                        st.session_state["show_profile_editor"] = False
                        st.rerun()
                    else:
                        st.error("Username cannot be empty.")
            with cancel_col:
                if st.button("Cancel", key="cancel_profile_changes", use_container_width=True):
                    st.session_state["show_profile_editor"] = False
                    st.rerun()


def build_tournament_questions() -> list[dict]:
    tournament_questions: list[dict] = []
    for category in CATEGORY_ORDER:
        sampled_questions = random.sample(
            QUESTIONS_BY_CATEGORY[category],
            min(TOURNAMENT_QUESTIONS_PER_CATEGORY, len(QUESTIONS_BY_CATEGORY[category])),
        )
        for question in sampled_questions:
            shuffled_options = question.options[:]
            random.shuffle(shuffled_options)
            tournament_questions.append(
                {
                    "category": category,
                    "question": Question(
                        category=question.category,
                        text=question.text,
                        options=shuffled_options,
                        correct_answer=question.correct_answer,
                        explanation=question.explanation,
                        difficulty=question.difficulty,
                        base_xp=question.base_xp,
                    ),
                }
            )
    random.shuffle(tournament_questions)
    return tournament_questions


def start_tournament(player1_name: str, player1_avatar: str, player2_name: str, player2_avatar: str) -> None:
    tournament_questions = build_tournament_questions()
    st.session_state["tournament_state"] = {
        "active": True,
        "completed": False,
        "winner_animation_shown": False,
        "player1": default_tournament_player(player1_name.strip(), player1_avatar),
        "player2": default_tournament_player(player2_name.strip(), player2_avatar),
        "current_player": 1,
        "current_round": 1,
        "questions": tournament_questions,
        "current_question_index": 0,
        "answer_locked": False,
        "selected_answer": None,
        "categories_used": [item["category"] for item in tournament_questions],
        "last_points": 0,
        "last_bonus": 0,
        "last_bonus_label": "",
    }


def reset_tournament_state() -> None:
    st.session_state["tournament_state"] = default_tournament_state()


def get_tournament_category_wins(tournament_state: dict) -> tuple[int, int]:
    player1_wins = 0
    player2_wins = 0
    for category in CATEGORY_ORDER:
        player1_correct = sum(
            1
            for answer in tournament_state["player1"]["answers"]
            if answer["category"] == category and answer["is_correct"]
        )
        player2_correct = sum(
            1
            for answer in tournament_state["player2"]["answers"]
            if answer["category"] == category and answer["is_correct"]
        )
        if player1_correct > player2_correct:
            player1_wins += 1
        elif player2_correct > player1_correct:
            player2_wins += 1
    return player1_wins, player2_wins


def advance_tournament_turn() -> None:
    tournament_state = st.session_state["tournament_state"]
    if tournament_state["current_question_index"] < len(tournament_state["questions"]) - 1:
        tournament_state["current_question_index"] += 1
        tournament_state["current_player"] = 2 if tournament_state["current_player"] == 1 else 1
        tournament_state["current_round"] = tournament_state["current_question_index"] + 1
        tournament_state["answer_locked"] = False
        tournament_state["selected_answer"] = None
        tournament_state["last_points"] = 0
        tournament_state["last_bonus"] = 0
        tournament_state["last_bonus_label"] = ""
    else:
        tournament_state["completed"] = True


def register_tournament_answer(selected_option: str) -> None:
    tournament_state = st.session_state["tournament_state"]
    question_item = tournament_state["questions"][tournament_state["current_question_index"]]
    question = question_item["question"]
    player_key = f"player{tournament_state['current_player']}"
    player = tournament_state[player_key]
    is_correct = is_correct_selection(selected_option, question.correct_answer)
    points_awarded = 0
    bonus_points = 0
    bonus_label = ""

    if is_correct:
        player["streak"] += 1
        player["longest_streak"] = max(player["longest_streak"], player["streak"])
        bonus_points, bonus_label, hot_streak, confetti = get_streak_bonus(player["streak"])
        points_awarded = 10 + bonus_points
        player["score"] += points_awarded
        if hot_streak:
            tournament_state["last_bonus_label"] = bonus_label
        if confetti:
            st.balloons()
    else:
        player["streak"] = 0

    player["answers"].append(
        {
            "category": question_item["category"],
            "question": question.text,
            "selected": selected_option,
            "correct_answer": question.correct_answer,
            "is_correct": is_correct,
            "points_awarded": points_awarded,
        }
    )

    tournament_state["answer_locked"] = True
    tournament_state["selected_answer"] = selected_option
    tournament_state["last_points"] = points_awarded
    tournament_state["last_bonus"] = bonus_points
    tournament_state["last_bonus_label"] = bonus_label


def render_tournament_sidebar() -> None:
    tournament_state = st.session_state["tournament_state"]
    render_profile_sidebar()
    st.sidebar.markdown(
        """
        <div class="sidebar-panel">
            <div class="sidebar-section-title">Tournament HUD</div>
        """,
        unsafe_allow_html=True,
    )
    if tournament_state["active"]:
        current_player_key = f"player{tournament_state['current_player']}"
        current_player = tournament_state[current_player_key]
        st.sidebar.markdown(
            f"""
            <div class="sidebar-mini-stat"><span>Round</span><strong>{tournament_state['current_round']}/{len(tournament_state['questions'])}</strong></div>
            <div class="sidebar-mini-stat"><span>Current Player</span><strong>{current_player['name']}</strong></div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.sidebar.markdown(
            """
            <div class="sidebar-mini-stat"><span>Status</span><strong>Setup</strong></div>
            <div class="sidebar-mini-stat"><span>Format</span><strong>50 Questions</strong></div>
            """,
            unsafe_allow_html=True,
        )
    st.sidebar.markdown("</div>", unsafe_allow_html=True)

    for player_key in ("player1", "player2"):
        player = tournament_state[player_key]
        active_class = ""
        if tournament_state["active"] and not tournament_state["completed"] and player_key == f"player{tournament_state['current_player']}":
            active_class = " active"
        st.sidebar.markdown(
            f"""
            <div class="tournament-player-card{active_class}">
                <div class="tournament-avatar">{player['avatar']}</div>
                <div class="tournament-name">{player['name'] or player_key.title()}</div>
                <div class="tournament-meta">Score: {player['score']} | Streak: {player['streak']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_tournament_setup() -> None:
    render_top_bar("👥 Tournament Mode Setup")
    st.markdown(
        """
        <div class="info-card">
            <h3>Tournament Rules</h3>
            <p>5 random questions from each of the 10 categories. Players alternate every turn for a 50-question battle.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    player1_col, player2_col = st.columns(2, gap="large")
    with player1_col:
        st.markdown("### Player 1")
        player1_name = st.text_input(
            "Player 1 Username",
            max_chars=20,
            placeholder="Enter Player 1 username",
            key="tournament_player1_name",
        )
        player1_avatar = st.selectbox(
            "Player 1 Avatar",
            options=PROFILE_AVATARS,
            key="tournament_player1_avatar",
        )
        st.markdown(
            f"""
            <div class="profile-preview">
                <div class="profile-preview-avatar">{player1_avatar}</div>
                <div class="profile-preview-name">{player1_name.strip() or "Player 1"}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with player2_col:
        st.markdown("### Player 2")
        player2_name = st.text_input(
            "Player 2 Username",
            max_chars=20,
            placeholder="Enter Player 2 username",
            key="tournament_player2_name",
        )
        player2_avatar = st.selectbox(
            "Player 2 Avatar",
            options=PROFILE_AVATARS,
            index=2,
            key="tournament_player2_avatar",
        )
        st.markdown(
            f"""
            <div class="profile-preview">
                <div class="profile-preview-avatar">{player2_avatar}</div>
                <div class="profile-preview-name">{player2_name.strip() or "Player 2"}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if st.button("Start Tournament", use_container_width=True):
        if player1_name.strip() and player2_name.strip():
            start_tournament(player1_name, player1_avatar, player2_name, player2_avatar)
            st.rerun()
        else:
            st.error("Please enter usernames for both players.")


def render_tournament_gameplay() -> None:
    tournament_state = st.session_state["tournament_state"]
    current_item = tournament_state["questions"][tournament_state["current_question_index"]]
    question = current_item["question"]
    current_player_key = f"player{tournament_state['current_player']}"
    current_player = tournament_state[current_player_key]

    render_top_bar("👥 Tournament Mode")
    render_progress_bar(
        (tournament_state["current_question_index"]) / len(tournament_state["questions"]),
        f"Round {tournament_state['current_round']}/{len(tournament_state['questions'])} | {current_player['name']}'s turn",
    )

    player_columns = st.columns(2, gap="large")
    for index, player_key in enumerate(("player1", "player2")):
        player = tournament_state[player_key]
        active_class = ""
        if player_key == current_player_key:
            active_class = " active"
        with player_columns[index]:
            st.markdown(
                f"""
                <div class="tournament-player-card{active_class}">
                    <div class="tournament-avatar">{player['avatar']}</div>
                    <div class="tournament-name">{player['name']}</div>
                    <div class="tournament-meta">Score: {player['score']}</div>
                    <div class="tournament-meta">Current streak: {player['streak']} | Best: {player['longest_streak']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        f"""
        <div class="question-card {'correct-state' if tournament_state['answer_locked'] and is_correct_selection(tournament_state['selected_answer'], question.correct_answer) else 'incorrect-state' if tournament_state['answer_locked'] else ''}">
            <div class="question-kicker">{CATEGORY_ICONS[current_item['category']]} {current_item['category']}</div>
            <h2 class="question-title">{question.text}</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )

    for row_start in range(0, 4, 2):
        columns = st.columns(2, gap="large")
        for offset, column in enumerate(columns):
            option_index = row_start + offset
            if option_index >= len(question.options):
                continue
            option_text = question.options[option_index]
            letter, option_color = OPTION_STYLES[option_index]
            with column:
                st.markdown(
                    f'<div class="option-pill" style="--option-color:{option_color};">{letter}</div>',
                    unsafe_allow_html=True,
                )
                if st.button(
                    f"{letter}. {option_text}",
                    key=f"tournament_{tournament_state['current_question_index']}_{option_index}",
                    disabled=tournament_state["answer_locked"],
                    use_container_width=True,
                ):
                    register_tournament_answer(option_text)
                    st.rerun()

    if tournament_state["answer_locked"]:
        is_correct = is_correct_selection(tournament_state["selected_answer"], question.correct_answer)
        if is_correct:
            st.markdown(
                f"""
                <div class="feedback-chip correct">
                    Correct! {current_player['name']} earned +{tournament_state['last_points']} points.
                </div>
                """,
                unsafe_allow_html=True,
            )
            if tournament_state["last_bonus"] > 0:
                st.markdown(
                    f"""
                    <div class="streak-banner">
                        <strong>{tournament_state['last_bonus_label']}</strong><br>
                        {current_player['name']} earned +{tournament_state['last_bonus']} streak bonus points.
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.markdown(
                f"""
                <div class="feedback-chip incorrect">
                    Incorrect. The correct answer is: {question.correct_answer}
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown(
            f"""
            <div class="info-card">
                <h3>Fun Fact</h3>
                <p>{question.explanation}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        next_label = "Finish Tournament" if tournament_state["current_question_index"] == len(tournament_state["questions"]) - 1 else "Next Turn"
        if st.button(next_label, use_container_width=True):
            advance_tournament_turn()
            st.rerun()


def render_tournament_results() -> None:
    tournament_state = st.session_state["tournament_state"]
    player1 = tournament_state["player1"]
    player2 = tournament_state["player2"]
    if not tournament_state["winner_animation_shown"] and player1["score"] != player2["score"]:
        st.balloons()
        tournament_state["winner_animation_shown"] = True

    player1_correct = sum(1 for answer in player1["answers"] if answer["is_correct"])
    player2_correct = sum(1 for answer in player2["answers"] if answer["is_correct"])
    player1_accuracy = (player1_correct / len(player1["answers"]) * 100) if player1["answers"] else 0
    player2_accuracy = (player2_correct / len(player2["answers"]) * 100) if player2["answers"] else 0
    player1_category_wins, player2_category_wins = get_tournament_category_wins(tournament_state)

    if player1["score"] > player2["score"]:
        winner_text = f"{player1['avatar']} {player1['name']} wins!"
    elif player2["score"] > player1["score"]:
        winner_text = f"{player2['avatar']} {player2['name']} wins!"
    else:
        winner_text = "It's a tie!"

    render_top_bar("🏆 Tournament Results")
    st.markdown(
        f"""
        <div class="question-card correct-state">
            <div class="question-kicker">Tournament Complete</div>
            <h2 class="question-title">{winner_text}</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )

    result_columns = st.columns(2, gap="large")
    result_data = [
        (player1, player1_accuracy, player1_category_wins),
        (player2, player2_accuracy, player2_category_wins),
    ]
    for column, (player, accuracy, category_wins) in zip(result_columns, result_data):
        with column:
            st.markdown(
                f"""
                <div class="tournament-player-card active">
                    <div class="tournament-avatar">{player['avatar']}</div>
                    <div class="tournament-name">{player['name']}</div>
                    <div class="tournament-meta">Final Score: {player['score']}</div>
                    <div class="tournament-meta">Accuracy: {accuracy:.0f}%</div>
                    <div class="tournament-meta">Longest Streak: {player['longest_streak']}</div>
                    <div class="tournament-meta">Categories Won: {category_wins}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    action_columns = st.columns(2)
    with action_columns[0]:
        if st.button("Play Again", use_container_width=True):
            reset_tournament_state()
            st.session_state["main_nav"] = "👥 Tournament Mode"
            st.rerun()
    with action_columns[1]:
        if st.button("Return to Main Menu", use_container_width=True):
            reset_tournament_state()
            st.session_state["main_nav"] = "Home"
            st.rerun()

def render_sidebar(active_category: str | None) -> None:
    game_state = st.session_state["game_state"]
    total_score = game_state["total_score"]
    streak = game_state["current_streak"]
    level = get_level(total_score)
    xp_progress = get_level_progress(total_score)

    render_profile_sidebar()

    st.sidebar.markdown(
        """
        <div class="sidebar-panel">
            <div class="sidebar-section-title">Player HUD</div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.markdown(
        f"""
        <div class="sidebar-mini-stat"><span>Total Score</span><strong>{total_score}</strong></div>
        <div class="sidebar-mini-stat"><span>Current Streak</span><strong>{streak}</strong></div>
        <div class="sidebar-mini-stat"><span>Level</span><strong>{level}</strong></div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.progress(xp_progress)
    st.sidebar.caption(f"XP to Level {level + 1}: {total_score % 100}/100")
    st.sidebar.markdown("</div>", unsafe_allow_html=True)

    st.sidebar.markdown(
        """
        <div class="sidebar-panel">
            <div class="sidebar-section-title">Lifelines</div>
        """,
        unsafe_allow_html=True,
    )
    lifelines = st.session_state["lifelines"]
    st.sidebar.markdown(
        f"""
        <div class="sidebar-mini-stat"><span>50/50</span><strong>{lifelines['fifty_fifty']}</strong></div>
        <div class="sidebar-mini-stat"><span>Hint</span><strong>{lifelines['hint']}</strong></div>
        <div class="sidebar-mini-stat"><span>Double XP</span><strong>{lifelines['double']}</strong></div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.markdown("</div>", unsafe_allow_html=True)

    st.sidebar.markdown(
        """
        <div class="sidebar-panel">
            <div class="sidebar-section-title">Category Runs</div>
        """,
        unsafe_allow_html=True,
    )

    for category in CATEGORY_ORDER:
        answered = get_completed_count(category)
        run_questions = st.session_state["quiz_states"][category]["run_questions"]
        total_questions = len(run_questions) if run_questions else QUESTIONS_PER_GAME
        highest_streak = st.session_state["category_stats"][category]["highest_streak"]
        unlocked = is_category_unlocked(category, total_score)
        if category == active_category:
            marker = "ACTIVE" if unlocked else "LOCKED"
        else:
            marker = ""
        if unlocked:
            category_meta = f"{answered}/{total_questions} completed | Best streak: {highest_streak}"
            progress_value = answered / total_questions if total_questions else 0.0
        else:
            unlock_cost = get_category_unlock_cost(category)
            xp_left = get_xp_to_unlock(category, total_score)
            category_meta = f"Unlock at {unlock_cost} XP | {xp_left} XP to go"
            progress_value = get_unlock_progress(category, total_score)
        st.sidebar.markdown(
            f"""
            <div class="category-row">
                <div class="category-row-title">
                    <span class="left">{CATEGORY_ICONS[category]} {category}</span>
                    <span style="color:{ACCENTS[category]}; text-shadow: 0 0 10px {ACCENTS[category]};">{marker}</span>
                </div>
                <div class="category-row-meta">{category_meta}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.sidebar.progress(progress_value)

    st.sidebar.markdown("</div>", unsafe_allow_html=True)


def render_home() -> None:
    render_top_bar(
        "Dive into the neon knowledge arena across film, sports, music, literature, art, and psychology."
    )
    random_fact = random.choice([question.explanation for question in QUESTIONS])
    total_score = st.session_state["game_state"]["total_score"]
    level = get_level(total_score)
    unlocked_count = sum(1 for category in CATEGORY_ORDER if is_category_unlocked(category, total_score))
    st.markdown(
        f"""
        <div class="hub-stat-grid">
            <div class="hub-stat">
                <div class="hub-stat-label">Question Pool</div>
                <div class="hub-stat-value">{len(QUESTIONS)}</div>
            </div>
            <div class="hub-stat">
                <div class="hub-stat-label">Unlocked</div>
                <div class="hub-stat-value">{unlocked_count}/{len(CATEGORY_ORDER)}</div>
            </div>
            <div class="hub-stat">
                <div class="hub-stat-label">Current Level</div>
                <div class="hub-stat-value">{level}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="fact-card">
            <h3>Did You Know?</h3>
            <p>{random_fact}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    st.markdown(
        """
        <div class="info-card">
            <h3>Enter The Hub</h3>
            <p>
                All {len(QUESTIONS)} questions are live across {len(CATEGORY_ORDER)} categories. Every run pulls
                <strong>{QUESTIONS_PER_GAME} random questions</strong>, and every correct answer earns <strong>+10 XP</strong>,
                builds your streak, and pushes you toward the next level. Use the sidebar to jump between trivia
                arenas and watch your category runs update live.
            </p>
            <p>
                Starter categories: <strong>Film</strong>, <strong>Sports</strong>, and <strong>Music</strong>.
                Earn XP to unlock Literature, Art, Psychology, Geography, Science, Food, and Video Game.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_quiz_page(category: str) -> None:
    maybe_trigger_level_up()
    questions = get_run_questions(category)
    total_questions = len(questions)
    state = st.session_state["quiz_states"][category]
    category_icon = CATEGORY_ICONS[category]
    answered_count = len(state["answers"])
    progress_value = answered_count / total_questions if total_questions else 0.0

    render_top_bar(f"{category_icon} {category} Trivia Arena")
    render_progress_bar(progress_value, f"Question {min(state['current_index'] + 1, total_questions)} of {total_questions}")

    if state["quiz_complete"]:
        st.markdown(
            f"""
            <div class="question-card correct-state">
                <div class="question-kicker">{category_icon} Run Complete</div>
                <h2 class="question-title">Final Score: {state["score"]}/{total_questions}</h2>
                <div class="feedback-chip correct">
                    You cleared the {category} arena. Your result has been logged in Score History.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button(f"Restart {category} Quiz"):
            reset_quiz_state(category)
            st.rerun()
        return

    current_index = state["current_index"]
    question = questions[current_index]
    st.markdown(
        (
            f'<div class="score-chip">{category_icon} Category Score: {state["score"]}/{total_questions}'
            f'<span class="difficulty-chip">{question.difficulty} | {question.base_xp} XP</span></div>'
        ),
        unsafe_allow_html=True,
    )

    card_state = ""
    if state["answer_checked"]:
        card_state = "correct-state" if state["is_correct"] else "incorrect-state"

    st.markdown(
        f"""
        <div class="question-card {card_state}">
            <div class="question-kicker">{category_icon} Rare Knowledge Drop</div>
            <h2 class="question-title">{question.text}</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if state["answer_checked"] and state["is_correct"] and st.session_state["game_state"]["show_xp_flash"]:
        st.markdown(
            f"<div class=\"xp-flash\">+{st.session_state['game_state']['xp_flash_value']} XP</div>",
            unsafe_allow_html=True,
        )
        if st.session_state["game_state"]["streak_bonus_value"] > 0:
            st.markdown(
                (
                    '<div class="streak-banner">'
                    f"<strong>{st.session_state['game_state']['streak_bonus_label']}</strong><br>"
                    f"Streak reward: +{st.session_state['game_state']['streak_bonus_value']} bonus XP"
                    "</div>"
                ),
                unsafe_allow_html=True,
            )

    lifeline_columns = st.columns(3, gap="small")
    with lifeline_columns[0]:
        if st.button(
            f"50/50 ({st.session_state['lifelines']['fifty_fifty']})",
            key=f"{category}_{current_index}_fifty",
            disabled=state["answer_checked"] or st.session_state["lifelines"]["fifty_fifty"] <= 0 or bool(state["hidden_options"]),
            use_container_width=True,
        ):
            use_fifty_fifty(category, question)
            st.rerun()
    with lifeline_columns[1]:
        if st.button(
            f"Hint ({st.session_state['lifelines']['hint']})",
            key=f"{category}_{current_index}_hint",
            disabled=state["answer_checked"] or st.session_state["lifelines"]["hint"] <= 0 or state["hint_text"] is not None,
            use_container_width=True,
        ):
            use_hint(category, question)
            st.rerun()
    with lifeline_columns[2]:
        if st.button(
            f"Double ({st.session_state['lifelines']['double']})",
            key=f"{category}_{current_index}_double",
            disabled=state["answer_checked"] or st.session_state["lifelines"]["double"] <= 0 or state["double_active"],
            use_container_width=True,
        ):
            use_double(category)
            st.rerun()

    if state["double_active"] and not state["answer_checked"]:
        st.markdown(
            """
            <div class="feedback-chip correct">
                Double XP armed. A correct answer on this question is worth +20 XP.
            </div>
            """,
            unsafe_allow_html=True,
        )

    if state["hint_text"] and not state["answer_checked"]:
        st.markdown(
            f"""
            <div class="feedback-chip">
                {state["hint_text"]}
            </div>
            """,
            unsafe_allow_html=True,
        )

    visible_options = [
        (option_index, question.options[option_index])
        for option_index in range(len(question.options))
        if question.options[option_index] not in state["hidden_options"]
    ]

    for row_start in range(0, len(visible_options), 2):
        columns = st.columns(2, gap="large")
        for offset, column in enumerate(columns):
            visible_index = row_start + offset
            if visible_index >= len(visible_options):
                continue
            option_index, option_text = visible_options[visible_index]
            letter, option_color = OPTION_STYLES[option_index]
            is_selected = state["selected_option"] == option_text
            is_correct_option = state["answer_checked"] and is_correct_selection(
                option_text, question.correct_answer
            )

            if state["answer_checked"]:
                if is_correct_option:
                    status_html = '<div class="option-status correct">Correct answer</div>'
                elif is_selected:
                    status_html = '<div class="option-status incorrect">Your choice</div>'
                else:
                    status_html = '<div class="option-status">&nbsp;</div>'
            elif is_selected:
                status_html = '<div class="option-status selected">Selected</div>'
            else:
                status_html = '<div class="option-status">&nbsp;</div>'

            with column:
                st.markdown(
                    f'<div class="option-pill" style="--option-color:{option_color};">{letter}</div>',
                    unsafe_allow_html=True,
                )
                if st.button(
                    f"{letter}. {option_text}",
                    key=f"{category}_{current_index}_{option_index}",
                    disabled=state["answer_checked"],
                    use_container_width=True,
                ):
                    register_answer(category, question, option_text)
                    st.rerun()
                st.markdown(status_html, unsafe_allow_html=True)

    if state["answer_checked"]:
        if state["is_correct"]:
            feedback_html = f"""
                <div class="feedback-chip correct">
                    Correct! Base reward: +{question.base_xp} XP{", doubled" if state["double_active"] else ""}.
                </div>
            """
        else:
            feedback_html = f"""
                <div class="feedback-chip incorrect">
                    Incorrect. The correct answer is: {question.correct_answer}
                </div>
            """
        st.markdown(feedback_html, unsafe_allow_html=True)
        st.markdown(
            f"""
            <div class="info-card">
                <h3>Fun Fact</h3>
                <p>{question.explanation}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        next_label = "Finish Quiz" if current_index == total_questions - 1 else "Next"
        if st.button(next_label, use_container_width=True):
            go_to_next_question(category, total_questions)
            st.rerun()
    else:
        st.markdown(
            """
            <div class="feedback-chip">
                Pick one neon option to lock in your answer. The result appears instantly and the next question waits for you.
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_score_history() -> None:
    render_top_bar("Session history, category runs, and completed quiz logs.")
    history = st.session_state["history"]

    if not history:
        st.markdown(
            """
            <div class="history-card">
                <h3>No Runs Logged Yet</h3>
                <p>Finish any category quiz to store the timestamp, category, and final score here.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    history_df = pd.DataFrame(history)
    st.markdown(
        """
        <div class="history-card">
            <h3>Score History</h3>
            <p>Your completed quiz runs are listed below.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.dataframe(history_df, use_container_width=True, hide_index=True)


def render_locked_category_page(category: str) -> None:
    total_score = st.session_state["game_state"]["total_score"]
    unlock_cost = get_category_unlock_cost(category)
    xp_left = get_xp_to_unlock(category, total_score)
    progress_value = get_unlock_progress(category, total_score)
    category_icon = CATEGORY_ICONS[category]

    render_top_bar(f"{category_icon} {category} Trivia Locked")
    render_progress_bar(progress_value, f"{total_score}/{unlock_cost} XP toward unlock")
    st.markdown(
        f"""
        <div class="question-card">
            <div class="question-kicker">{category_icon} Unlock Required</div>
            <h2 class="question-title">{category} unlocks at {unlock_cost} XP.</h2>
            <div class="feedback-chip">
                You need <strong>{xp_left} more XP</strong> to enter this category. Keep playing starter
                categories or any already unlocked arena to earn more XP.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


ensure_session_state()

if "profile" not in st.session_state:
    apply_theme("#00FFFF")
    render_profile_creation_page()
    st.stop()

tournament_active = st.session_state["tournament_state"]["active"] or st.session_state["tournament_state"]["completed"]

if "main_nav" not in st.session_state:
    st.session_state["main_nav"] = "Home"

if tournament_active:
    st.session_state["main_nav"] = "👥 Tournament Mode"
    nav_options = ["👥 Tournament Mode"]
else:
    nav_options = [
        "Home",
        "🎬 Film Trivia",
        "🏅 Sports Trivia",
        "🎵 Music Trivia",
        "📚 Literature Trivia",
        "🖼️ Art Trivia",
        "🧠 Psychology Trivia",
        "🌍 Geography Trivia",
        "🔬 Science Trivia",
        "🍔 Food Trivia",
        "🎮 Video Game Trivia",
        "👥 Tournament Mode",
        "Score History",
    ]

st.sidebar.title("Navigation")
selected_page = st.sidebar.radio(
    "Choose a page",
    options=nav_options,
    key="main_nav",
)

selected_quiz_category = PAGE_TO_CATEGORY.get(selected_page)
active_accent = ACCENTS.get(selected_quiz_category, "#00FFFF" if selected_page == "Home" else "#FFFFFF")
if selected_page == "👥 Tournament Mode":
    active_accent = "#00FFFF"
apply_theme(active_accent)
if selected_page == "👥 Tournament Mode":
    render_tournament_sidebar()
else:
    render_sidebar(selected_quiz_category)
last_quiz_page = st.session_state.get("last_quiz_page")

if selected_quiz_category:
    if is_category_unlocked(selected_quiz_category):
        if last_quiz_page and last_quiz_page != selected_quiz_category:
            reset_quiz_state(selected_quiz_category)
        st.session_state["last_quiz_page"] = selected_quiz_category

if selected_page == "Home":
    render_home()
elif selected_page == "🎬 Film Trivia":
    render_quiz_page("Film") if is_category_unlocked("Film") else render_locked_category_page("Film")
elif selected_page == "🏅 Sports Trivia":
    render_quiz_page("Sports") if is_category_unlocked("Sports") else render_locked_category_page("Sports")
elif selected_page == "🎵 Music Trivia":
    render_quiz_page("Music") if is_category_unlocked("Music") else render_locked_category_page("Music")
elif selected_page == "📚 Literature Trivia":
    render_quiz_page("Literature") if is_category_unlocked("Literature") else render_locked_category_page("Literature")
elif selected_page == "🖼️ Art Trivia":
    render_quiz_page("Art") if is_category_unlocked("Art") else render_locked_category_page("Art")
elif selected_page == "🧠 Psychology Trivia":
    render_quiz_page("Psychology") if is_category_unlocked("Psychology") else render_locked_category_page("Psychology")
elif selected_page == "🌍 Geography Trivia":
    render_quiz_page("Geography") if is_category_unlocked("Geography") else render_locked_category_page("Geography")
elif selected_page == "🔬 Science Trivia":
    render_quiz_page("Science") if is_category_unlocked("Science") else render_locked_category_page("Science")
elif selected_page == "🍔 Food Trivia":
    render_quiz_page("Food") if is_category_unlocked("Food") else render_locked_category_page("Food")
elif selected_page == "🎮 Video Game Trivia":
    render_quiz_page("Video Game") if is_category_unlocked("Video Game") else render_locked_category_page("Video Game")
elif selected_page == "👥 Tournament Mode":
    if st.session_state["tournament_state"]["active"]:
        if st.session_state["tournament_state"]["completed"]:
            render_tournament_results()
        else:
            render_tournament_gameplay()
    else:
        render_tournament_setup()
else:
    render_score_history()
