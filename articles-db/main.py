# Developers: Lyndon Hallett, Khoi Le, Justin Robertson
# Last edited date: November 24, 2022
# Allows users to interact with a MongoDB database, and perform actions based on the assignment description

# Import necessary libraries and/or library functions/methods
import sys
from pymongo import MongoClient

# Determines whether or not to move to previous/next page in display of results, and how much to move
def determine_page_info(request, page_min, size):
    flag = 1
    if (request.lower() == 'b'): # If request is back, move back a page if page num >= 2
        if (page_min > 0):
            page_min -= 5
        else:
            print("\nNo previous pages\n")
            flag = 0
    if (request.lower() == 'n'): # If request is forward, move forward a page if page num <= (num pages - 1)
        if (page_min + 5 < size):
            page_min += 5
        else:
            print("\nNo further pages\n")
            flag = 0
    return flag, page_min

# Print a page of references, where the id, title, year, of each reference is printed
def print_ref_page(ref_info, page_min, fields):
    for i in range(page_min, min(len(ref_info), page_min + 5)):
        print(str(i+1) + ".") # Number the references printed for user friendliness
        for field in fields:
            print(field + ": " + str(ref_info[i][field]))
        print()

# For a particular article, print its title, abstract, id, venue, year, and authors of the article
def view_article_details(collection, result):
    fields = list(result.keys())
    print()
    for field in fields: # Iterate through printable fields
        if (field != "references" and field != "_id"):
            if (field == 'authors'): # If field is authors, make sure to print out each author on separate line
                print("authors:")
                for i in result[field]:
                    print(i)
                print('\n')
            else:
                print(field + ": " + str(result[field]) + '\n') # Otherwise, simply print field and value
    if ("references" in fields):
        others = list(result["references"]) # Get the list of articles referencing the passed in article
        search = {"$or": []}
        for ref_id in others:
            search["$or"].append({"id": ref_id})
        ref_info = list(collection.find(search)) # Find information of all references
        if (not len(ref_info)):
            print("No information on referenced articles\n") # Let user know if no info on references is available
        else:
            print("Here is the information on the references:")
            page_min = 0
            flag = 1 # If flag is 1, we print a page of references
            prompt = "Initial"
            while (prompt != ""):
                if (flag):
                    print_ref_page(ref_info, page_min, ["id", "title", "year"]) # Print page of references
                flag = 1
                prompt = input("Type 'b' to go to previous page, 'n' to go to next page, or press enter to exit: ")
                if (prompt.lower() == 'b' or prompt.lower() == 'n'):
                    flag, page_min = determine_page_info(prompt, page_min, len(ref_info)) # Update flag and page_min values
    else:
        print("Article has no references\n") # Let user know article has no references

# Gets the keywords for the article search (we assume no spaces)
def get_keywords():
    words = []
    word = input("Please enter a keyword (only press enter to stop entering keywords): ")
    while (word != ""):
        words.append(word.lower())
        word = input("Please enter a keyword (only press enter to stop entering keywords): ")
    return words

# The user adds an article to the collection by providing a unique id, a title, a list of authors and a year
def add_article(collection):
    # Prompt for an id until we can enter a unique one
    while(True):
        aid = input("Enter a unique id: ")
        returned_id = list(collection.find({"id": aid}))
        if (returned_id == []):
            break
        else:
            print("The id is already taken, please try again.")
    title = input("Enter a title: ")
    authors = []
    author_input = input("Enter an author (Press enter to stop entering authors): ")
    # Continue adding the author names to the list until the user presses enter
    while(author_input != ""):
        authors.append(author_input)
        author_input = input("Enter an author (Press enter to stop entering authors): ")
    year = input("Enter a year: ")
    # Create the dictionary to be inserted
    # Im pretty sure None is null in mongoDB but need to double check
    new_article = {
        "abstract": "",
        "authors": authors,
        "n_citation": 0,
        "references": [""],
        "title": title,
        "venue": "",
        "year": year,
        "id": aid,
    }
    # Insert the article into the collection
    collection.insert_one(new_article)

# Lists the top n venues. For each venue, its name and number of articles are printed, sorted by how many articles reference the venue (most->least)
def list_venues(db, collection):
    top_n = int(input("Enter a number n: "))
    a2 = collection.aggregate([{"$unwind": {"path" : "$references"}},
                             {"$group": {"_id": "$references", "count": {"$sum": 1}}},
                            {"$match": {"_id": {"$ne": ''}, "count":{"$gt": 0}}},
                            {"$sort": {"count": -1}}])
    print("\nHere are the results:\n")
    k = 0
    for i in a2:
        if (k == top_n):
            break
        finding = collection.find({"id": {"$eq": i["_id"]}})
        for j in finding:
            a1 = collection.aggregate([{"$group": {"_id": "$venue", "count": {"$sum": 1}}}, \
                {"$match": {"_id": {"$eq": j["venue"]}, "count": {"$gt": 0}}}, \
                             {"$sort": {"count": -1}}])
            for l in a1:
                if (l['_id'] != ''):
                     print("Venue: " + l['_id'])
                     print("Number of articles in venue: " + str(l['count']))
                     print("Number of articles that reference a paper in venue: " + str(i['count']))
                     print()
                     k += 1

# Print a page of authors, printing their name and the number of publications they appear in
def print_authors(results, page_min, size):
    for i in range(page_min, min(page_min+5, size)):
        print(str(i+1) + ".")
        print("Author name: {}".format(results[i]["_id"]))
        print("Number of publications: {}\n".format(results[i]["count"]))

# Print more details about a certain author, in particular for all their publications, the title, year, and venue
def print_author_spec(results, page_min, size):
    for i in range(page_min, min(size, page_min + 5)):
        print(str(i+1) + ".")
        print("Title: " + results[i]["title"])
        print("Year: " + results[i]["year"])
        print("Venue: " + results[i]["venue"])
        print()

# Allows the user to view more information about a particular author
def view_author_details(collection, author):
    # Get all articles the author is in, and obtain information for each one. Sort by year (most recent first)
    results = list(collection.aggregate([{"$match": {"$text": {"$search": "\"{}\"".format(author)}}}, \
                                         {"$unwind": "$authors"}, \
                                         {"$match": {"authors": {"$regex": '{}'.format(author), "$options": 'i'}}}, \
                                         {"$sort": {"year": -1}}]))
    flag = 1 # Flag of 1 indicates we print author spec page
    page_min = 0
    request = "initial"
    print()
    while(request != ""):
        if (flag):
            print_author_spec(results, page_min, len(results)) # Print a page of articles with respective information
        flag = 1
        request = input("Type 'b' to go to previous page, 'n' to go to next page, or press enter to exit: ")
        if (request.lower() == 'b' or request.lower() == 'n'):
            flag, page_min = determine_page_info(request, page_min, len(results))

# Allows the user to search for authors based on if a prompted keyword is in their name
def search_authors(collection):
    word = input("Please enter a keyword: ")
    # Get the list of authors. To do this, we
    # 1. Find all articles that have the keyword via our text index
    # 2. Project the fields we need (id, author name)
    # 3. Of those articles, get the ones where the keyword is specifically in the authors name
    # 4. Group by author name, and for each author get number of publications they are in
    # 5. Sort by number of publications
    results = list(collection.aggregate([{"$match": {"$text": {"$search": "\"{}\"".format(word)}}}, \
                                         {"$project": {"id": "$id", "authors": "$authors", "_id": 0}}, \
                                         {"$unwind": "$authors"}, \
                                         {"$match": {"authors": {"$regex": '{}'.format(word), "$options": 'i'}}}, \
                                         {"$group": {"_id": "$authors", "count": {"$sum": 1}}}, {"$sort": {"count": -1}}]))
    flag = 1
    page_min = 0
    request = "initial"
    print()
    while(request != ""):
        if (flag):
            print_authors(results, page_min, len(results)) # Print a page of authors
        flag = 1
        request = input("Type 'a' to view more information about the author, 'b' to go to previous page, 'n' to go to next page, or press enter to exit: ")
        if (request.lower() == 'b' or request.lower() == 'n'):
            flag, page_min = determine_page_info(request, page_min, len(results)) # Determine what to do with pages
        if (request.lower() == 'a'):
            i = input("\nEnter the number cooresponding to the author you wish to see more information about: ")
            view_author_details(collection, results[int(i)-1]["_id"]) # If request == 'a', we view details about a specific author
            break

# Print a page of articles, in particular for each article its id, title, year, and venue
def print_page(results, page_min, size):
    for i in range(page_min, min(size, page_min + 5)):
        print(str(i+1) + ".")
        print("Article Id: " + str(results[i]["_id"]))
        print("Title: " + str(results[i]["title"]))
        print("Year: " + str(results[i]["year"]))
        print("Venue: " + str(results[i]["venue"]))
        print()

# Allows the user to search for articles
# For articles to match, they must contain all keywords the user provides
def search_articles(database, collection):
    # Get keywords
    words = get_keywords()
    string = ""
    for word in words:
        # Word by word, formulate string to efficiently search with our index
        string += "\"{}\"".format(word)
    results = collection.find({"$text": {"$search": string}}) # Search for articles
    print("\nSearched! Counting documents for processing...")
    results = list(results)
    size = len(results) # Get how many articles were returned
    page_min = 0
    request = "Initial"
    flag = 1
    while (request != ""):
        if (flag):
            print_page(results, page_min, size) # Print page of articles
        flag = 1
        request = input("Type 'v' to view more information about the article, 'b' to go to previous page, 'n' to go to next page, or press enter to exit: ")
        if (request.lower() == 'b' or request.lower() == 'n'):
            flag, page_min = determine_page_info(request, page_min, size)
        if (request.lower() == 'v'):
            i = input("\nEnter the number cooresponding to the article you wish to see more information about: ")
            view_article_details(collection, results[int(i)-1]) # View details of a specific article
            break

# The main control screen. Allows users to select actions to interact with database, or to exit the program
def main_screen(database, collection):
    while (1): 
        print("1. Search for articles")
        print("2. Search for authors")
        print("3. List the venues")
        print("4. Add an article")
        print("5. Exit program")
        request = input("Please enter a number cooresponding to one of the above commands: ")
        if (request == "1"):
            search_articles(database, collection)
        elif (request == "2"):
            search_authors(collection)
        elif (request == "3"):
            list_venues(database, collection)
        elif (request == "4"):
            add_article(collection)
        elif (request == "5"):
            return
        else:
            print("\nNo such command is possible\n")
        
# main
def main():
    # Get the port number that the database server is running on
    port_number = input("Please enter the port number the database server is running on: ")
    client_path = "mongodb://localhost:{}".format(port_number)
    client  = MongoClient(client_path) # Get the client path
    db = client['291db']
    collection = db['dblp']
    main_screen(db, collection) # Move to functionality
    client.close()

main()
