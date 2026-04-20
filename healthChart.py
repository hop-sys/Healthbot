import pandas as pd

# load your data into a dataframe
df = pd.read_csv("health_data.csv")
# print(df)

print("Healthbot: Hello there, I am your health assistance bot. Ask me about any symptoms.")


while True:
    # 1. Get the user input and store it nito a variable
    user_text = input("\n You: ").lower()

    # 2. Check if the users wants to exit
    if user_text == "quit":
        print("Healthbot: Goodbye! Nice being of service to you. Stay healthy.")
        break

    # 3. Create a variable that will store the details structure in the .csv file
    found_answer = False

    # 4. Come up with a loop that loops through the entire dataframe created before
    for index, row in df.iterrows():
        # clean up the keywords from the csv row
        keywords_list = str(row['Keywords']).split(',')

        # Below we check every keyword in that given row(Keyword)
        for word in keywords_list:
            clean_word = word.strip().lower()

            # if the keyword is inside of the users sentence
            if clean_word in user_text:
                print("Healthbot:", row["Response"])
                found_answer = True
                break # stops looking at other keywords_list

            if found_answer:
                break # stops looking at other answers since we already found a match

                # If we went through the entire/whole csv file and never found any match of the keywords
                # we need to display a message to the user

    if not found_answer:
        print("Healthbot: Sorry I don't know that one, try asking for something else.")