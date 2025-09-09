# Developers: Lyndon Hallett, Khoi Le, Justin Robertson
# Last edited date: November 3, 2022
# Allows users and artists to interact with a database, and perform actions based on the assignment description

from re import U
import sqlite3
import time
import sys
from getpass import getpass

connection = None
cursor = None
session_num = 0

def connect(path):
    global connection, cursor
    connection = sqlite3.connect(path)
    cursor = connection.cursor()
    cursor.execute(' PRAGMA foreign_keys=ON; ')
    connection.commit()


# Adds a song to the songs table.
# If the title and duration of a song already is performed by the artist, 
# we either reject or ask to confirm adding the song to the table
def artist_add_song(user_id):
    title = input("\nEnter the title of the song you wish to add: ")
    duration = input("Enter the duration of the song you wish to add: ")
    while (not duration.isnumeric()):
        print("This duration is not valid.")
        duration = input("Enter the duration of the song you wish to add: ")
    cursor.execute("SELECT s.sid FROM songs s, perform p, artists a WHERE s.sid=p.sid" + \
         " AND a.aid=p.aid AND LOWER(a.aid)=:uid AND LOWER(s.title)=:title AND LOWER(s.duration)=:duration;", \
            {'uid': user_id.lower(), 'title': title.lower(), 'duration': duration.lower()})
    if (cursor.fetchone()): # If we find the artists already has a song with title and duration inputted
        request = input("\nThis song exists already in the database. \n" + \
            "Are you sure you want to add the song to the database? (Type 0 to reject, 1 to confirm): ")
        if (request == '0'): # If they want to reject adding the song, we return out of function
            print("Song addition rejected.\n")
            return
    cursor.execute("""SELECT MAX(sid) FROM songs;""")
    new_id = cursor.fetchone()[0]
    new_id = new_id+1 if new_id else 1 # New song_id = max_id + 1 if there is a song in songs table, otherwise 1
    cursor.execute("""INSERT INTO songs VALUES ("{}", "{}", {});""".format(new_id, title, str(duration)))
    cursor.execute("""INSERT INTO perform VALUES ('{}', '{}');""".format(user_id, new_id))
    while (1):
        extra_artist = input("Enter the artist id of artists that also perform the song" + \
            " (Press enter to skip/end): ")
        if (extra_artist == ""):
            break
        # Check and see if the artist exists in the artists table
        cursor.execute("SELECT aid FROM artists WHERE LOWER(aid)='{}'".format(extra_artist.lower()))
        result = cursor.fetchone()
        if (result and result[0] == user_id):
            print("Cannot add yourself as a second performer.\n")
        elif (result):
            cursor.execute("""INSERT INTO perform VALUES ('{}', '{}');""".format(extra_artist, new_id))
        else:
            print("No such artist exists.\n")


# Returns a list of the top three fans, and the three playlists that have the largest # of the artists songs
def top_fans_playlists(user_id):
    cursor.execute("""SELECT u.uid, u.name FROM artists a, perform p, songs s, listen l, users u \
        WHERE p.aid=a.aid AND LOWER(a.aid)=:uid AND s.sid=p.sid AND l.sid=s.sid AND l.uid=u.uid \
            GROUP BY l.uid ORDER BY SUM(s.duration*l.cnt) DESC LIMIT 3;""", {'uid': user_id.lower()})
    top_users = cursor.fetchall()
    if (not top_users):
        print("\nNo users found that listen to this artist.")
    else:
        if (len(top_users) == 1):
            print("\nHere is the artist's top listener:\n")
        else:
            print("\nHere are the top " + str(len(top_users)) + " users that listen to this artist:\n")
        for user in top_users:
            print(f'User ID: {user[0]:7}Name: {user[1]}')
    cursor.execute("""SELECT p.pid, p.title FROM users u, playlists p, plinclude pl, artists a, songs s, \
        perform p WHERE LOWER(a.aid)=:uid AND a.aid=p.aid AND p.sid=s.sid AND s.sid=pl.sid AND \
            p.pid=pl.pid GROUP BY p.pid ORDER BY COUNT(s.sid) DESC LIMIT 3;""", {'uid': user_id.lower()})
    top_playlists = cursor.fetchall()
    if (not top_playlists):
        print("\nNo playlists were found containing the artists's songs.")
    else:
        if (len(top_playlists) == 1):
            print("\nHere is the only playlist containing any of the artist's songs:\n")
        else:
            print("\nHere are the top " + str(len(top_playlists)) + " playlists that contain the largest number of their songs:\n")
        for playlist in top_playlists:
            print(f'Playlist ID: {str(playlist[0]):7}Title: {playlist[1]}')
    print()


# Once a song is chosen, prompt the user to take an action with the song they chose
def handle_songs(user_id, song_id):
    while (True):
        print("\n1. Listen to the song")
        print("2. See more information about the song")
        print("3. Add the song to a playlist")
        print("4. Exit song handler menu")
        request = input("Please choose a song action from the choices above: ")
        if (request == '1'):
            listen_to_song(user_id, song_id)
        elif (request == '2'):
            show_more_info(user_id, song_id)
        elif (request == '3'):
            add_song_playlist(user_id, song_id)
        elif (request == '4'):
            break
        else:
            print("\nInvalid input. Please try again.")


# Allow the user to listen to a song
# If the song hasn't been listened to by the user, add a row to the listen table
# Otherwise, increase listen count for the song by 1 for the user
def listen_to_song(user_id, song_id):
    if (not session_num):
        start_session(user_id)
    cursor.execute("""SELECT * FROM listen WHERE uid=:uid AND sno=:sno AND sid=:sid;""", {'uid': user_id, 'sno': session_num, 'sid': song_id})
    result = cursor.fetchone()
    if (not result):
        cursor.execute("""INSERT INTO listen VALUES (:uid, :sno, :sid, 1);""", {'uid': user_id, 'sno': session_num, 'sid': song_id})
    else:
        cursor.execute("""UPDATE listen SET cnt=cnt+1 WHERE uid=:uid AND sno=:sno AND sid=:sid;""", {'uid': user_id, 'sno': session_num, 'sid': song_id})
    print("\nSong listened to.\n")


# Shows more information about the song selected
# Shows the ID number, title, and duration of the song
# Also shows what artists perform it and what playlists the song is in
def show_more_info(user_id, song_id):
    print("\nHere is the complete song information:\n")
    cursor.execute("""SELECT sid, title, duration FROM songs WHERE sid=:sid;""", {'sid': song_id})
    song = cursor.fetchone()
    print("ID number of song: {}".format(song[0]))
    print("Title of song: {}".format(song[1]))
    print("Duration of song: {}\n".format(song[2]))
    cursor.execute("""SELECT a.name FROM artists a, songs s, perform p WHERE p.sid=s.sid AND a.aid=p.aid AND s.sid=:songid;""", {"songid": song_id})
    artists = cursor.fetchall()
    print("List of artists who sing/perform the song:\n")
    for artist in artists:
        print(artist[0])
    cursor.execute("""SELECT p.title FROM playlists p, plinclude pl, songs s WHERE pl.sid=s.sid AND p.pid=pl.pid AND s.sid=:songid;""", {"songid": song_id})
    playlist_names = cursor.fetchall()
    print("\nList of playlists the song belongs in:\n")
    for playlist_name in playlist_names:
        print(playlist_name[0])
    print("\nReturning to handling songs menu...\n")
    handle_songs(user_id, song_id)


# Adds a song to a new or existing playlist
# If user wants to add to new playlist, create new playlist and add song to it
# If users wants to add to existing playlist, simply just add song 
def add_song_playlist(user_id, song_id):
    max_playid = None
    request = input("Would you like to add the song to a new playlist or an existing playlist (for new type 0, existing type 1): ")
    if (request == '0'):
        cursor.execute("""SELECT MAX(pid) FROM playlists;""")
        max_playid = cursor.fetchone()
        if (max_playid):
            new_playid = int(max_playid[0]) + 1
        else:
            max_playid = 1
        title = input("Please enter a title for your playlist: ")
        entries = (new_playid, title, user_id)
        cursor.execute("""INSERT INTO playlists VALUES (?, ?, ?);""", entries)
        entries = (new_playid, song_id)
        cursor.execute("""INSERT into plinclude VALUES (?, ?, 1);""", entries)
    elif (request == '1'):
        playid = input("Please enter the id of the playlist you want to add the song to: ")
        entries = (playid, song_id)
        cursor.execute('SELECT * FROM plinclude WHERE pid=? and sid=?;', entries)
        result = cursor.fetchall()
        if (result):
            print("\nThat song is already in the playlist. Could not add song. Back to song handler...")
        else:
            cursor.execute("""SELECT pid FROM playlists WHERE LOWER(pid)=:id;""", {'id': playid.lower()})
            playlist = cursor.fetchone()
            if (playlist):
                cursor.execute("""SELECT MAX(sorder) FROM plinclude WHERE LOWER(pid)=:playid;""", {'playid': playid.lower()})
                max_order_number = cursor.fetchone()
                entries = (playid, song_id, max_order_number[0]+1)
                cursor.execute("""INSERT INTO plinclude VALUES (?, ?, ?);""", entries)
                print("\nSong added to playlist successfully. Back to song handler...")
            else:
                print("Playlist does not exist. Back to song handler...")
    else:
        print("Invalid input. Back to song handler...")


# End the current session
def end_session(user_id):
    global session_num
    if (session_num):
        cursor.execute('''SELECT max(sno) FROM sessions WHERE uid=:id;''', {'id': user_id.lower()})
        max = cursor.fetchone()[0]
        current_date_time = time.strftime("%Y-%m-%d %H:%M:%S")
        entries = (current_date_time, user_id, max)
        cursor.execute('UPDATE sessions SET end=? WHERE uid=? and sno=?;', entries)
        print("\n--------Session Ended--------\n")
        session_num = 0
    else:
        print("\nThere is no session to end.\n")

# Start a new session
def start_session(user_id):
    global session_num
    if (not session_num):
        cursor.execute("""SELECT max(sno) FROM sessions WHERE uid=:id;""", {'id':user_id.lower()})
        max = cursor.fetchone()
        val = 1 if max is None else max[0] + 1 # max is 1 if no session exists for user, else their max session number + 1
        current_date_time = time.strftime("%Y-%m-%d %H:%M:%S")
        entries = (user_id, val, current_date_time)
        cursor.execute('''INSERT INTO sessions VALUES(?,?,?, NULL);''', entries)
        print("\n--------Session Started--------\n")
        session_num = val
    else:
        print("\nSession already in effect. Cannot start new session.\n")

def ask_for_song(user_id, songs):
    request = input("Select a song id to perform further actions with such song: ")
    cursor.execute("""SELECT sid FROM songs WHERE sid=:id;""", {'id': request})
    result = cursor.fetchall()
    found = 0
    if (not result):
        print("\nSong does not exist. Heading to previous menu now...\n")
        return
    for song in songs:
        if (len(song) == 4):
            if (song[1] == result[0][0] and song[0] == 's'):
                found = 1
        elif (len(song) == 3):
            if (song[0] == result[0][0]):
                found = 1
    if (result and found):
        handle_songs(user_id, result[0][0])
    else:
        print("\nSong is not part of searched results. Heading to previous menu now...\n")

def display_songs_art(user_id, artist_id):
    print("Here is information of all of the songs that the artist has performed:\n")
    cursor.execute("""SELECT s.sid, s.title, s.duration FROM songs s, artists a, perform p WHERE p.sid=s.sid AND p.aid=a.aid AND a.aid=:id;""", {'id': artist_id})
    results = cursor.fetchall()
    for result in results:
        print(f"Song Id: {result[0]:10} Title: {result[1]:25} Duration: {result[2]:4}")
    ask_for_song(user_id, results)

# Searches for artists that have an inputted word in their artist name or in the title of one of their songs
def search_artists(user_id):
    wants = input("\nEnter one or more unique keywords to use to search artists, seperated by spaces: ")
    wants = wants.split(" ")
    words = []
    for word in wants:
        if word not in words:
            words.append(word)
    query = "WITH counts(id, count) AS (With sloop(num1, aid) AS (WITH songlist(sid) AS ("
    for word in words:
        query += "SELECT sid FROM songs WHERE title LIKE '%{}%'".format(word)
        if (word != words[len(words)-1]):
            query += " UNION ALL "
    query += ") SELECT COUNT(s.sid), a.aid FROM artists a, songlist s, perform p WHERE \
        s.sid=p.sid AND a.aid=p.aid GROUP BY a.aid), aloop(num2, aid) AS (WITH a_info(aid) AS ("
    for word in words:
        query += "SELECT aid FROM artists WHERE name LIKE '%{}%'".format(word)
        if (word != words[len(words)-1]):
            query += " UNION ALL "
    query += ") SELECT COUNT(aid), aid FROM a_info GROUP by aid) "
    query += "SELECT aid, num1 FROM sloop LEFT OUTER JOIN aloop USING (aid) UNION SELECT \
        aid, num2 FROM aloop LEFT OUTER JOIN sloop USING (aid)) "
    query += "SELECT id, SUM(count) FROM counts GROUP BY id ORDER BY SUM(count) DESC;"
    cursor.execute(query)
    results = []
    firsts = cursor.fetchall()
    for result in firsts:
        cursor.execute("""SELECT a.name, a.aid, a.nationality, COUNT(s.sid) FROM artists a, perform p, \
            songs s WHERE s.sid=p.sid AND p.aid=a.aid AND a.aid=:aid;""", {'aid': result[0]})
        results.append(cursor.fetchone())
    if (not results):
        print("There are no results of your search.\n")
    else:
        page = 0
        ask = "b"
        no_print = 0
        while (ask == "b" or ask == "n"):
            if (not no_print):
                if (len(results) >= 5):
                    print("Page " + str(int(page / 5 + 1)) + ":")
                for item in range(page, min(page+5, len(results))):
                    print('Name: {} ID: {} Nationality: {} # of songs performed: {}'.format(results[item][0], results[item][1], results[item][2], results[item][3]))
            no_print = 0
            ask = input("\nType 'a' to search an artist, 'n' to go to next page, 'b' to go back a page, anything else to return to main screen: ").lower()
            print()
            if (ask == 'n'):
                if (page+5 < len(results)):
                    page += 5
                else:
                    print("No further pages.")
                    no_print = 1
            if (ask == 'b'):
                if (page > 0):
                    page -= 5
                else:
                    print("No previous pages.")
                    no_print = 1
        if (ask == 'a'):
            while (True):
                print("1. Select an Artist\n")
                print("2. Exit\n")
                request = input("Enter the number cooresponding to one of the above commands: ")
                if (request[0] == '1'):
                    request = input("Enter the artist id: ")
                    cursor.execute("""SELECT aid, name FROM artists WHERE aid=:aid;""", {'aid': request})
                    result = cursor.fetchone()
                    if (result):
                        for artist in results:
                            if (artist[1] == result[0]):
                                display_songs_art(user_id, result[0])
                                return
                        print("Artist not in the searched list. Try again.")
                    else:
                        print("Artist does not exist. Please try again.")
                elif(request[0] == '2'):
                    return
                else:
                    print('\nInvalid Input. Please try again.\n')

# Searches for songs and playlists that contain inputted words in their titles
def search_songs_playlists(user_id):
    wants = input("\nEnter one or more unique keywords to use to search songs or playlists, seperated by spaces: ")
    wants = wants.split(" ")
    words = []
    for word in wants:
        if word not in words:
            words.append(word)
    query = "WITH results(id, count, type) AS (WITH sloop(sid, num, type1) AS (WITH songlist(sid) AS ("
    for word in words:
        query += "SELECT sid FROM songs WHERE title LIKE '%{}%'".format(word)
        if (word != words[len(words)-1]):
            query += " UNION ALL "
    query += ") SELECT sid, COUNT(sid), 'Song' FROM songlist GROUP by sid), ploop(pid, num2, type2) AS (WITH plays(pid) AS ("
    for word in words:
        query += "SELECT pid FROM playlists WHERE title LIKE '%{}%'".format(word)
        if (word != words[len(words)-1]):
            query += " UNION ALL "
    query += ") SELECT pid, COUNT(pid), 'Playlist' FROM plays GROUP BY pid) SELECT sid, num, type1 FROM sloop UNION ALL SELECT pid, num2, type2 FROM ploop) "
    query += "SELECT id, count, type FROM results ORDER BY count DESC;"
    cursor.execute(query)
    results = cursor.fetchall()
    if (results):
        print("\nHere are your search results:\n")
        page = 0
        print_outs = []
        for result in results:
            if (result[2] == 'Song'):
                cursor.execute("""SELECT sid, title, duration FROM songs WHERE sid=:id;""", {'id': result[0]})
            else:
                cursor.execute("""SELECT p.pid, p.title, SUM(s.duration) FROM songs s, plinclude pl, playlists p WHERE p.pid=pl.pid AND s.sid=pl.sid AND p.pid=:id;""", {'id': result[0]})
            newresult = cursor.fetchone()
            print_outs.append([result[2], newresult[0], newresult[1], newresult[2]])
        ask = "b"
        no_print = 0
        while (ask == "b" or ask == "n"):
            if (not no_print):
                if (len(print_outs) >= 5):
                    print("Page " + str(int(page / 5 + 1)) + ":")
                for item in range(page, min(page+5, len(print_outs))):
                    print('Type: {} ID: {} Title: {} Duration: {}'.format(print_outs[item][0], print_outs[item][1],print_outs[item][2], print_outs[item][3]))
            no_print = 0
            ask = input("\nType 's' to search for song, 'p' to get playlist information, 'n' to go to next page, 'b' to go back a page, anything else to return to main screen: ").lower()
            print()
            if (ask == 'n'):
                if (page+5 < len(print_outs)):
                    page += 5
                else:
                    print("No further pages.")
                    no_print = 1
            if (ask == 'b'):
                if (page > 0):
                    page -= 5
                else:
                    print("No previous pages.")
                    no_print = 1
        if (ask == 's'):
            ask_for_song(user_id, print_outs)
        elif (ask == 'p'):
            request = input("Select a playlist id to see information about it: ")
            for print_out in print_outs:
                if (print_out[0] == 'Playlist' and print_out[1] == int(request)):
                    print("\nHere are all of the songs in the playlist, and some information for each one:")
                    cursor.execute("""SELECT s.sid, s.title, s.duration FROM songs s, plinclude pl, playlists p WHERE p.pid=pl.pid AND s.sid=pl.sid AND LOWER(p.pid)=:id;""", {'id': request.lower()})
                    results = cursor.fetchall()
                    for result in results:
                        print("Song ID: {} Title: {} Duration: {}".format(result[0], result[1], result[2]))
                    print()
                    return
            print("Could not find desired playlist. Returning back to main menu...\n")
    else:
        print("There are no results for your search.\n")
    
# Main Screen for users after login
def move_to_program_user(user_id):
    while(True):
        print("1. Start a session\n")
        print("2. Search for songs and playlists\n")
        print("3. Search for artists\n")
        print("4. End the session\n")
        print("5. Logout\n")
        print("6. Exit Program\n")
        request = input("Enter the number cooresponding to one of the above commands: ")
        if (request[0] == '1'):
            start_session(user_id)
        elif (request[0] == '2'):
            search_songs_playlists(user_id)
        elif (request[0] == '3'):
            search_artists(user_id)
        elif (request[0] == '4'):
            end_session(user_id)
        elif (request[0] == '5'):
            if (session_num):
                end_session(user_id)
            else:
                print()
            start_screen()
        elif (request[0] == '6'):
            system_exit()
        else:
            print("Invalid input. Please try again.")

# Main screen for artist after login
def move_to_program_artist(user_id):
    while(True):
        print("1. Add a song\n")
        print("2. Find top fans and playlists\n")
        print("3. Logout\n")
        request = input("Enter the number cooresponding to one of the above commands: ")
        if (request[0] == '1'):
            artist_add_song(user_id)
        elif (request[0] == '2'):
            top_fans_playlists(user_id)
        elif (request[0] == '3'):
            start_screen()
            break
        else:
            print("\nInvalid input.\n")

# Get user id for login
def get_user_id():
    return input("Please enter your system user id: ")

# Get password for login
def get_password():
    # Use getpass so input will be invisable on the command line - Justin
    password = getpass("Please enter your password: ")
    return password

def attempt_login():
    username = get_user_id()
    password = get_password()
    print()
    cursor.execute('''SELECT uid, pwd FROM users WHERE uid=:id AND pwd =:pd''', {'id': username.lower(), 'pd': password})
    user_result = cursor.fetchone()
    cursor.execute('''SELECT aid, pwd FROM artists WHERE aid =:id AND pwd=:pd''', {'id': username.lower(), 'pd': password})
    artist_result = cursor.fetchone()
    if (user_result and artist_result):
        print("Would you like to login as")
        print("1. User")
        print("2. Artist\n")
        response = input("Enter the number cooresponding to one of the above commands: ")
        if (response[0] == '1'):
            if (user_result):
                move_to_program_user(user_result[0])
        elif (response[0] == '2'):
            if (artist_result):
                move_to_program_artist(artist_result[0])
        else:
            print("Invalid input. Headed back to login screen.\n")
            login()
    elif (user_result):
        move_to_program_user(user_result[0])
    elif (artist_result):
        move_to_program_artist(artist_result[0])
    else:
        print("The given id and password are not recognized. Headed back to login screen.\n")
        login()

def login():
    while (True):
        print("Would you like to")
        print("1. Login")
        print("2. Exit back to starting screen\n")
        response = input("Enter the number cooresponding to one of the above commands: ")
        print()
        if (response[0] == '1'):
            return attempt_login()
        elif (response[0] == '2'):
            return start_screen()
        else: 
            print("Invalid input. Please try again.")
    
# Signup a user to the system
def attempt_signup():
    user_id = get_user_id()
    cursor.execute("SELECT * FROM users WHERE uid=:id;", {'id': user_id.lower()})
    user_input = cursor.fetchone()
    if (user_input is not None):
        print("That username is already taken. Please try again.\n")
        signup()
    name = input("Please enter your name: ")
    pwd = get_password()
    if (user_id is None or name is None or pwd is None):
        print("Cannot have null values when signing up")
        signup()
    cursor.execute()
    cursor.execute("""INSERT INTO users VALUES (:uid, :name, :pwd);""",\
         {"uid": user_id, "name": name, "pwd": pwd})
    print("\n")
    print("\nSigning in now...\n")
    move_to_program_user(user_id)

# Signup screen for users only
# Users can attempt to sign in or return to the starting screen
def signup():
    while (True):
        print("Would you like to")
        print("1. Sign up")
        print("2. Exit back to starting screen\n")
        response = input("Enter the number cooresponding to one of the above commands: ")
        print()
        if (response[0] == '1'):
            return attempt_signup() # Attempt to signup
        elif (response[0] == '2'):
            return start_screen() # Go back to start screen
        else: 
            print("Invalid input. Please try again.")

# Show the first screen (login/signup screen)
# Allows the user to login, signup, or exit the program
def start_screen():
    login_choice = '0'
    while (login_choice != 'E'):
        if (login_choice == 'L'):
            return login()
        elif (login_choice == 'S'):
            return signup()
        else:
            login_choice = input("Type S to signup, type L to login, type E to exit program: ").upper()
            print()
    system_exit()

# Exit the program, making sure to end a session if it is open
def system_exit():
    # Automatically close session if one is still one
    cursor.execute('SELECT * FROM sessions WHERE end is NULL;')
    session = cursor.fetchone()
    if (session_num and session):
        end_session(session[0]) # End session if one is open
    connection.commit() # Commit changes to database
    connection.close() # Close database
    exit(0)

# main function
def main():
    global connection, cursor
    path = "./" + sys.argv[1]
    connect(path)
    print("\nWelcome to the system!\n")
    start_screen()
    connection.commit()
    connection.close()

if __name__ == "__main__":
    main()
