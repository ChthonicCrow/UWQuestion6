import pandas as pd
from flask import Flask, request
 

#Let's reload, and filter the original datafile. I want this code to stand on it's own.
with open('data/crunchbase_odm_orgs.csv',newline='') as csvfile: #Load file data to 'nyc_companies' then close the file.
    nyc_companies = pd.read_csv(csvfile)
nyc_companies = nyc_companies[nyc_companies['city'] == 'New York'] #Filter


#Start working on the app
app = Flask("Title Lookup")

@app.route('/', methods=['GET', 'POST'])
def lookup():
    if request.method == 'GET':
        #Display a form to enter the title query, modified from exercise
        return '''<form method="POST">
                    <label for="title">Enter a company:</label>
                    <input type="text" name="title" id="title" placeholder="Enter a company">
                    <button type="submit">Submit</button>
                  </form>'''
    else:
        #Now let's take the exercise try/except and turn it into something useful for this question
        try:
            title = request.form['title'] #Get the user input.

            if title is None or title =="": #Check to make sure there was input.
                raise KeyError()
            
            title_filtered = nyc_companies[nyc_companies['name'].str.contains(title, case = False)] #Filter the list.

            if len(title_filtered) == 0: #Check for no matches.
                raise KeyError()
            
            return title_filtered.to_json(orient='index') #Convert and return the json list
        
        except KeyError:
            #And if the return fails.
            return "Error: Unable to return data."

app.run(host='localhost', port=5006)