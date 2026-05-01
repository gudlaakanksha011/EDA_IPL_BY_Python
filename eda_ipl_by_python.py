# -*- coding: utf-8 -*-
"""EDA_IPL_BY_Python.ipynb

Original file is located at
    https://colab.research.google.com/drive/11FhIaZgrcix1lGTiiS94gxHf0q_TaN98

# Importing the required Libraries
"""

# Commented out IPython magic to ensure Python compatibility.
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
%matplotlib inline
import plotly.express as px
import plotly.graph_objects as go

"""# Reading the CSV files"""

file = pd.read_csv("/content/deliveries.csv")
file.head()

file1 = pd.read_csv("/content/matches.csv")
file1.head()

"""# Basic Data Cleaning"""

file1.team1.replace({'Rising Pune Supergiants' : 'Rising Pune Supergiant'},regex=True,inplace=True)
file1.team2.replace({'Rising Pune Supergiants' : 'Rising Pune Supergiant'},regex=True,inplace=True)
file1.winner.replace({'Rising Pune Supergiants' : 'Rising Pune Supergiant'},regex=True,inplace=True)
file1.venue.replace({'Feroz Shah Kotla Ground':'Feroz Shah Kotla',
                    'M Chinnaswamy Stadium':'M. Chinnaswamy Stadium',
                    'MA Chidambaram Stadium, Chepauk':'M.A. Chidambaram Stadium',
                     'M. A. Chidambaram Stadium':'M.A. Chidambaram Stadium',
                     'Punjab Cricket Association IS Bindra Stadium, Mohali':'Punjab Cricket Association Stadium',
                     'Punjab Cricket Association Stadium, Mohali':'Punjab Cricket Association Stadium',
                     'IS Bindra Stadium':'Punjab Cricket Association Stadium',
                    'Rajiv Gandhi International Stadium, Uppal':'Rajiv Gandhi International Stadium',
                    'Rajiv Gandhi Intl. Cricket Stadium':'Rajiv Gandhi International Stadium'},regex=True,inplace=True)
file1.head()

"""# Analyzing the overall statistics of the Tournament

#Analysis of the Venues for the Tournament

#Creating a list of the Top 20 Cities where the most number of matches have been played.
"""

city_counts=file1.groupby('city').apply(lambda x:x['city'].count()).reset_index(name='Match Counts')
top_cities_order=city_counts.sort_values(by='Match Counts',ascending=False)
top_cities=top_cities_order[:20]
print('Top 20 Cities with the maximum number of Matches Played:\n',top_cities)
plt.figure(figsize=(9,9))
# autopct='%1.1f%%' formats the percentage displayed on each slice to one decimal place, and startangle=30 rotates the starting point of the first slice by 30 degrees counter-clockwise.
plt.pie(top_cities['Match Counts'],labels=top_cities['city'],autopct='%1.1f%%', startangle=30)
# plt.axis('equal'): This ensures that the pie chart is drawn as a perfect circle rather than an ellipse.
plt.axis('equal')
plt.title('Top Cities that have hosted IPL Matches',size=20)

"""# Creating the list of the Top 20 venues where the most number of IPL matches have been played."""

# applying(lambda x:x['venue'].count()) then counts the number of occurrences of each venue within its respective group. This effectively tells us how many matches were played at each stadium.
venue_counts=file1.groupby('venue').apply(lambda x:x['venue'].count()).reset_index(name='Match Counts')
top_venues_order=venue_counts.sort_values(by='Match Counts',ascending=False)
top_venues=top_venues_order[:20]
print('Top 20 Stadiums with the maximum number of Matches Played:\n',top_venues)
plt.figure(figsize=(9,9))
# autopct='%1.1f%%' formats the percentage displayed on each slice to one decimal place, and startangle=30 rotates the starting point of the first slice by 40 degrees counter-clockwise.
plt.pie(top_venues['Match Counts'],labels=top_venues['venue'],autopct='%1.1f%%', startangle=40)
# plt.axis('equal'): This ensures that the pie chart is drawn as a perfect circle rather than an ellipse.
plt.axis('equal')
plt.title('Top Stadiums that have hosted IPL Matches',size=20)

"""# Player Level Analysis

# Creating the list of Top 10 Scoring Batsman
"""

# apply(lambda x:np.sum(x['batsman_runs'])) then calculates the sum of 'batsman_runs' for each batsman within their respective group. This gives the total runs scored by each player.
batting_tot=file.groupby('batsman').apply(lambda x:np.sum(x['batsman_runs'])).reset_index(name='Runs')
batting_sorted=batting_tot.sort_values(by='Runs',ascending=False)
top_batsmen=batting_sorted[:10]
print('The Top 10 Batsmen in thr Tournament are:\n',top_batsmen)
# This uses the plotly.express library to create an interactive bar chart.
# hover_data=['batsman'] ensures that hovering over a bar shows the batsman's name.
fig = px.bar(top_batsmen, x='batsman', y='Runs',
             hover_data=['batsman'], color='Runs',title='Top 10 Batsmen in IPL- Seasons 2008-2019')
fig.show()

"""# Creating the list of the Top 10 highest scorers in a match"""

# groups the raw file (deliveries data) by match_id and batsman
# For each 'innings', it calculates the total runs scored (np.sum(x['batsman_runs'])).
batting_ings=file.groupby(['match_id','batsman']).apply(lambda x:np.sum(x['batsman_runs'])).reset_index(name='Innings Runs')
batting_ings_sorted=batting_ings.sort_values(by='Innings Runs',ascending=False)
# This selects the top 10 rows from the sorted DataFrame, giving you the 10 highest individual scores in IPL history.
top_batsmen_scores=batting_ings_sorted[:10]
# Similar to the first step, this groups the file by match_id and batsman.
# However, instead of summing runs, x['batsman_runs'].count() counts the number of balls faced by each batsman in each innings.
batsman_ball_faced=file.groupby(['match_id','batsman']).apply(lambda x:x['batsman_runs'].count()).reset_index(name='Balls Faced')
# This merges the top_batsmen_scores DataFrame with the batsman_ball_faced DataFrame.
# The inner merge is performed on match_id and batsman, ensuring that only the records corresponding to the top 10 performances (for which both runs and balls faced are known) are kept
batsmen_performance=pd.merge(top_batsmen_scores,batsman_ball_faced,how='inner',left_on=['match_id','batsman'],right_on=['match_id','batsman'])
batsmen_performance['Strike Rate for Match']=batsmen_performance['Innings Runs']*100/batsmen_performance['Balls Faced']
# This merges the batsmen_performance data back with the original file DataFrame to potentially pull in other relevant details from the file for these specific top performances.
batsmen_innings=pd.merge(batsmen_performance,file,how='inner',left_on=['match_id','batsman'],right_on=['match_id','batsman'])
# This selects a specific range of columns (from the second column up to, but not including, the eighth column) from the batsmen_innings DataFrame. This is likely done to focus on relevant performance metrics and identifying details.
batsmen_innings_req=batsmen_innings.iloc[:,1:8]
# After the merge, there might be duplicate rows if a single top performance is spread across multiple entries in the original file (e.g., each ball is a separate entry). This line removes any such duplicate rows, ensuring each top performance is represented uniquely.
batsmen_innings_req_2=batsmen_innings_req.drop_duplicates()
print('The Top 10 Batting Performances in the IPL History are:\n',batsmen_innings_req_2)
x=batsmen_innings_req_2['batsman']
y1=batsmen_innings_req_2['Strike Rate for Match']
y2=batsmen_innings_req_2['Innings Runs']
plt.figure(figsize=(10,5))
# These lines generate two scatter plots on the same figure: one showing the strike rate for each top performance against the batsman, and another showing the runs scored against the batsman.
plt.scatter(x,y1)
plt.scatter(x,y2)
plt.xlabel('Batsmen',size=15)
plt.ylabel('Strike Rate/Innings Score',size=15)
plt.title('IPL Best batting performances in a Match',size=20)
plt.xticks(rotation=60)
# This adds a legend to the plot, clarifying which set of points represents 'Strike Rate' and which represents 'Runs', with a specified legend font size.
plt.legend(['Strike Rate','Runs'],prop={'size':20})

"""# Observation
 Chris Gayle and AB de Villiers have appeared twice in the Top 10 run scorer list. Both have represented RCB, when they have enlisted their Top 2 scores- which are in the Top 10 list of IPL History- making RCB achieve Top 4 spots out of 10, Followed by CHennai Super Kings with 2 spots. A very surprising observation lies in the fact that all the bowling teams against whom the top scores in a match is achieved are different- and comprises of 4 Teams who have been IPL champions (Out of 5).

# Creating a list of the top 10 Bowlers with highest number of wickets
"""

#Run Out is not considered as a wicket in the Bowler's account- hence we shall be removing them first and creating a new DataFrame with bowling_wickets
bowling_wickets=file[file['dismissal_kind']!='run out']
# here we are grouping by bowler and dropping any NaN or missing values and reset index by name wickets
bowling_tot=bowling_wickets.groupby('bowler').apply(lambda x:x['dismissal_kind'].dropna()).reset_index(name='Wickets')
# here we are counting the wickets for each bowler
bowling_wick_count=bowling_tot.groupby('bowler').count().reset_index()
bowling_top=bowling_wick_count.sort_values(by='Wickets',ascending=False)
# This selects the top 10 rows from the sorted bowling_top DataFrame. It specifically selects only the 'bowler' and 'Wickets' columns to create the top_bowlers DataFrame.
top_bowlers=bowling_top.loc[:,['bowler','Wickets']][0:10]
print('The Top Wicket Takers in the Tournament are:\n',top_bowlers)
# hover_data=['bowler'] ensures that hovering over a bar shows the bowler's name.
fig = px.bar(top_bowlers, x='bowler', y='Wickets',
             hover_data=['bowler'], color='Wickets',title='Top 10 Bowlers in IPL- Seasons 2008-2019')
fig.show()

# Creating a list of the Top 10 Wicket Takers in a match of IPL

#Run Out is not considered as a wicket in the Bowler's account- hence we shall be removing them first
# here we are dropping the NaN or missing values so we can count the actual values
match_bowling_tot=bowling_wickets.groupby(['match_id','bowler']).apply(lambda x:x['dismissal_kind'].dropna()).reset_index(name='Wickets')
# here we are grouping the dataframe by match id and bowler and counting the wickets for each bowler in each match
match_bowling_wick_count=match_bowling_tot.groupby(['match_id','bowler']).count().reset_index()
match_bowling_top=match_bowling_wick_count.sort_values(by='Wickets',ascending=False)
# This selects the top 10 rows from the sorted DataFrame, specifically picking out the match_id, bowler, and Wickets for the 10 best bowling performances.
match_top_bowlers=match_bowling_top.loc[:,['match_id','bowler','Wickets']][0:10]
# here we are grouping by match_id and bowler
# For each bowler in each match, it calculates the sum of total_runs (which includes all runs scored off their bowling, including extras). This gives the 'Runs Conceeded'.
match_bowling_runs=file.groupby(['match_id','bowler']).apply(lambda x:np.sum(x['total_runs'])).reset_index(name='Runs Conceeded')
# his merges the match_top_bowlers DataFrame (top 10 wicket-taking performances) with the match_bowling_runs DataFrame (runs conceded).
# The merge is done using match_id and bowler to combine the wickets taken and runs conceded for each of these top performances.
match_bowler_performance=pd.merge(match_top_bowlers,match_bowling_runs,how='inner',left_on=['match_id','bowler'],right_on=['match_id','bowler'])
match_bowler_performance['Runs per Wicket']=match_bowler_performance['Runs Conceeded']/match_bowler_performance['Wickets']
# This merges the match_bowler_performance DataFrame back with the original file DataFrame. This is likely done to bring in additional contextual information for each of these top performances, such as opposing team, inning, etc.
bowler_innings=pd.merge(match_bowler_performance,file,how='inner',left_on=['match_id','bowler'],right_on=['match_id','bowler'])
# This selects a specific range of columns (from the second to the eighth column) from the merged bowler_innings DataFrame. This is done to focus on the most relevant details for these top performances.
bowler_innings_req=bowler_innings.iloc[:,1:8]
# after merge their might be duplicates so drop it
bowler_innings_req_2=bowler_innings_req.drop_duplicates()
print('The Top 10 Batting Performances in the IPL History are:\n',bowler_innings_req_2)
x=bowler_innings_req_2['bowler']
y1=bowler_innings_req_2['Wickets']
y2=bowler_innings_req_2['Runs per Wicket']
plt.figure(figsize=(10,5))
plt.scatter(x,y1)
# Creates a line plot for 'Runs per Wicket' for each bowler, with the line colored red ('r').
plt.plot(x,y2,'r')
plt.xlabel('Bowlers',size=15)
plt.ylabel('Runs per Wicket/Wickets',size=15)
plt.title('IPL Best bowling performances in a Match',size=20)
plt.xticks(rotation=60)
plt.legend(['Runs per Wicket','Wickets'],prop={'size':15})

"""# Observation
The Team whose players have taken most number of 5+ wickets in a match are Mumbai Indians. No wonder, they have been awarded the trophy most number of times, due to their outstanding performances. The Team against which the maximum number of 5 wickets have been recorder is Sunrisers Hyderabad. This is somewhat due to the lack of middle order batsmen in Sunrisers team in the recent years.

# Creating a list of the top 10 fielders (including Wicket Keepers)
"""

#Creating a list of the best fielders- Considering Catch,Run Out and Stumpings
# Filter for actual dismissals (where dismissal_kind is not NaN) and count occurrences of each fielder
fielder_dismissals = file[file['dismissal_kind'].notna()]['fielder'].value_counts().reset_index()
fielder_dismissals.columns = ['fielder', 'Dismissals'] # Rename columns explicitly
fielder_list_max = fielder_dismissals.sort_values(by='Dismissals', ascending=False)
# top 10 fielders
top_fielders = fielder_list_max[0:10]
print('The Best Fielders(and WicketKeepers) in the Tournament are:\n',top_fielders)
# by hovering we get the fielders name
fig = px.bar(top_fielders, x='fielder', y='Dismissals',
             hover_data=['fielder'], color='Dismissals',title='Top 10 Fielders in IPL- Seasons 2008-2019')
fig.show()

"""# Observation:
Wicketkeepers have a better dismissal record. Out of the top 10, 4 have been regular keepers while 2 have been part-time keepers. One of the primary reason is stumpings are credited only to wicketkeepers. Although it is actually unfair to map the fielders and Wicket keeprs- but since in the data there is no distinction available based on the position of the players- and many Wicket Keepers have also played matches- as normal fielders, we go ahead with the given explanation

# Calculating the Strike Rate of a batsman who has scored more than or equal to a Target Run (The Target Run variable can be changed as per requirement- We have consdiered that the batsman has scored a minimum of 1000 runs)
"""

Target_run=1000
# grouping by batsman with the sum of runs of each batsman
batting_tot=file.groupby('batsman').apply(lambda x:np.sum(x['batsman_runs'])).reset_index(name='Runs')
# grouping by the count of runs of each batsman
batsman_balls_faced=file.groupby('batsman').count()
batsman_balls_faced_count=batsman_balls_faced['ball'].reset_index(name='Balls Faced')
# merging the number od balls faced and total runs of each batsman
batsman_runs_balls=pd.merge(batting_tot,batsman_balls_faced_count,left_on='batsman',right_on='batsman',how='outer')
batsman_strike_rate=batsman_runs_balls.groupby(['batsman','Runs']).apply(lambda x:((x['Runs'])/(x['Balls Faced']))*100).reset_index(name='Strike Rate')
plt.scatter(batsman_strike_rate['Runs'],batsman_strike_rate['Strike Rate'])
plt.plot(np.mean(batsman_strike_rate['Strike Rate']),'r')
plt.xlabel('Batsman Runs',size=15)
plt.ylabel('Strike Rate',size=15)
plt.title('Overall Runs vs Strike Rate Analysis',size=25)
plt.show()
batsman_strike_rate_list=batsman_strike_rate.sort_values(by='Strike Rate',ascending=False)
# finding the batsman whose runs are above 1000
batsman_strike_rate_above_target_runs=batsman_strike_rate_list[batsman_strike_rate_list['Runs']>=Target_run]
# top 10 high strike rate batsman
top_strike_rate_batsman=batsman_strike_rate_above_target_runs.loc[:,['batsman','Runs','Strike Rate']][0:10]
print('The Top 10 batsmen having highest strike rate, scoring atleast {} Runs:\n'.format(Target_run),top_strike_rate_batsman)
plt.plot(top_strike_rate_batsman['batsman'],top_strike_rate_batsman['Strike Rate'],color='r')
plt.scatter(top_strike_rate_batsman['batsman'],top_strike_rate_batsman['Strike Rate'],color='g')
plt.xlabel('Batsman',size=15)
plt.ylabel('Strike Rate',size=15)
plt.title('Top 10 Batsmen Strike Rate Analysis',size=25)
plt.xticks(rotation=60)

"""# Observations:
The Strike Rate is basically defined as the runs scored by the Batsman if he faces 100 Balls. A Strike Rate of 179.95, achieved by AD Russel, is a huge value in the game of Cricket and hence he is regarded as one of the best hard-hitters and finishers of the game. Also there are many outliers as evident from the scatterplot. B. Stanlake has scored 5 runs from 2 balls- which makes his strike rate as high as 250.00, but that won't be a suitable comparison to the players who have maintained their performance through all the seasons.

# Calculating the Economy rate of Bowlers who have bowled more than the entered Ball Limit (The Ball Limit variable can be changed as per requirement- We have considered the bowler has atleast bowled 1000 deliveries)
"""

Ball_Limit=1000
# grouping the datframe by bowlers and their total runs conceeded
bowling_runs=file.groupby('bowler').apply(lambda x:np.sum(x['total_runs'])).reset_index(name='Runs Conceeded')
bowling_balls=file.groupby('bowler').count()
bowled_balls=bowling_balls['ball'].reset_index(name='Balls Bowled')
# merging the total no of runs conceeded and balls bowled
bowler_stats=pd.merge(bowling_runs,bowled_balls,left_on='bowler',right_on='bowler',how='outer')
bowler_economy_rate=bowler_stats.groupby(['bowler','Balls Bowled']).apply(lambda x:(((x['Runs Conceeded'])/(x['Balls Bowled']))*6)).reset_index(name='Economy Rate')
plt.scatter(bowler_economy_rate['Balls Bowled'],bowler_economy_rate['Economy Rate'],color='g')
plt.xlabel('Balls Bowled',size=15)
plt.ylabel('Economy Rate',size=15)
plt.title('Balls vs Economy Rate Analysis',size=25)
plt.show()
bowler_best_economy_rate=bowler_economy_rate.sort_values(by='Economy Rate',ascending=True)
# finding the economy rate of bowlers who bowled more than 1000
bowler_best_economy_rate_condition=bowler_best_economy_rate[bowler_best_economy_rate['Balls Bowled']>=Ball_Limit]
# top 10 best economy bowlers
top_10_economy=bowler_best_economy_rate_condition.loc[:,['bowler','Balls Bowled','Economy Rate']][0:10]
print('The Top 10 bowlers having best economy rate, bowling atleast {} balls:\n'.format(Ball_Limit),top_10_economy)
plt.plot(top_10_economy['bowler'],top_10_economy['Economy Rate'],color='y')
plt.scatter(top_10_economy['bowler'],top_10_economy['Economy Rate'],color='b')
plt.xlabel('Bowlers',size=15)
plt.ylabel('Economy Rate',size=15)
plt.title('Top 10 Bowler Economy Rate Analysis',size=25)
plt.xticks(rotation=60)

"""# Observation
The Scatter Plot depicts there are many existing outliers. Players having very low ball counts have shown very high values of economy rate, as well as extremely low values- The counts of which are low, but there are examples in the dataset. These are the potential outliers, which we need to ignore in our analysis. Hence we have chosen the bowlers who have bowled a particular number of balls,and thus we are able to identify the best choice among the entire list.

# Creating a list of the Players who have achieved highest number of 'player of the Match Awards'
"""

potm=file1.groupby('player_of_match').apply(lambda x:x['player_of_match'].count()).reset_index(name='Player of the Match Awards')
potm_sort=potm.sort_values(by='Player of the Match Awards',ascending=False)
potm_top=potm_sort[0:15]
plt.plot(potm_top['player_of_match'],potm_top['Player of the Match Awards'],color='b')
plt.bar(potm_top['player_of_match'],potm_top['Player of the Match Awards'],color='y')
plt.xlabel('Players')
plt.ylabel('Player of the Match Award Count')
plt.title('Top 15 Players who have won most the Player of the Match trophies',size=15)
plt.xticks(rotation=60)

"""#Observation
 Most of the 'Match of the Man' award winners have been Batsmen and All rounders. Bowlers are not present in the Top 15 list. This is clearly indicative of the bias against the bowlers in the Tournament. Let me quote an icident in this regard. In the 2009 Season, Anil Kumble had achieved a 5 Wicket haul, with an economy rate of 1.57 in a match for Royal Challengers bangalore- which is still one of the best performnaces in the history of IPL. But he was not awarded a 'man of the Match' award for that Match. It went to Rahul Dravid for scoring a 48*.

#Best all rounder performance- Considering Batting Factor, Bowling Factor and Fielding Factor.These parameters can be manipulated as per requirement. Showing the Top 10 list.

PS. We have calculated the Overall Scores based on the following metrics:

Batting Factor=0.5, i.e. For each Run scored, the overall contribution of the player will be 0.5
Bowling Factor=15,i.e. For each Wicket Taken, the overall contribution of the player will be 15
Fielding Factor=10, i.e. For each dismissal, the overall contribution of the player will be 10
The sum of all these contributions will be used to calculate the overall score and to rank the best players of the Tournament.
"""

batting_factor=0.5
bowling_factor=15.0
fielding_factor=10.0
# This merges the batting_sorted (top batsmen by runs) and bowling_top (top bowlers by wickets) DataFrames. It uses an inner merge, meaning it only includes players who appear in both lists
all_rounding_1=pd.merge(batting_sorted,bowling_top,left_on='batsman',right_on='bowler',how='inner')
# This takes the combined batting/bowling data (all_rounding_1) and merges it with fielder_list_max (top fielders by dismissals). A left merge is used here to ensure all players from all_rounding_1 are retained, even if they don't appear in the fielder_list_max. If a player isn't in fielder_list_max, their 'Dismissals' column will likely be NaN.
all_rounding_2=pd.merge(all_rounding_1,fielder_list_max,left_on='batsman',right_on='fielder',how='left')
# This crucial step calculates the 'Overall Score' for each player. It groups the merged data by batsman, Runs, Wickets, and Dismissals (to ensure unique player entries) and then applies a lambda function. This function multiplies the Runs by batting_factor, Wickets by bowling_factor, and Dismissals by fielding_factor, and sums these weighted values to get the 'Overall Score'. reset_index turns the result back into a DataFrame.
all_rounding_performance=all_rounding_2.groupby(['batsman','Runs','Wickets','Dismissals']).apply(lambda x:(((x['Runs'])*batting_factor)+((x['Wickets'])*bowling_factor)+((x['Dismissals'])*fielding_factor))).reset_index(name='Overall Score')
best_all_round_performance=all_rounding_performance.sort_values(by='Overall Score',ascending=False)
# gets the top 10 all rounderers
best_overall=best_all_round_performance.loc[:,['batsman','Runs','Wickets','Dismissals','Overall Score']][0:10]
print('The top 10 best players overall are:\n',best_overall)
plt.figure(figsize=(10,10))
plt.plot(best_overall['batsman'],best_overall['Runs']*batting_factor,'g')
plt.plot(best_overall['batsman'],best_overall['Wickets']*bowling_factor,'r')
plt.plot(best_overall['batsman'],best_overall['Dismissals']*fielding_factor,'y')
plt.plot(best_overall['batsman'],best_overall['Overall Score'])
plt.xlabel('The Top 10 performers',size=15)
plt.ylabel('Scoring Units',size=15)
plt.xticks(rotation=60)
plt.title('Overall Performance by Top 10 Performers in IPL-2008-2019',size=20)
plt.legend(['Run Points','Wicket Points','Dismissal Points','Overall Score'])

"""# Observation
The main reason of keeping the Batting Factor so low as compared to the Bowling an f Fielding parameter is- the number of runs socred in a match is far more than the number of wickets that can be taken by the Teams. Hence inorder to make this list not too much inclined only towards batsmen, we have kept the factor to a very low Value. In the Top 10 we see 3 Batsmen,6 All Rounders and 1 Bowler making up into the list of the most utility players.

# The Scores by an Entered list of Batsmen- through all the Seasons of IPL from 2008-2019.
"""

batsman_list_req=['MS Dhoni','V Kohli','SC Ganguly']
# t filters the main file DataFrame (which likely contains detailed ball-by-ball data, indicated by the earlier deliveries.csv load) to include only the rows where the 'batsman' column matches any of the names in batsman_list_req. This creates a new DataFrame, batsman, containing only data related to these specific players.
batsman=file[file.batsman.isin(batsman_list_req)]
# For each of these groups (i.e., for each batsman's innings in a match), it calculates the sum of 'batsman_runs', which gives the total runs scored by that batsman in that particular match.
batsman_run=batsman.groupby(['match_id','batsman']).apply(lambda x:np.sum(x['batsman_runs'])).reset_index(name='Runs')
#bat_list=batsman.batsman.unique()
plt.figure(figsize=(30,10))
# This loop iterates through each batsman's name in your batsman_list_req (e.g., first 'MS Dhoni', then 'V Kohli', etc.). The plotting steps inside this loop are executed for each batsman individually.
for name in batsman_list_req:
    # for the current name, this filters the batsman_run DataFrame to get all the individual innings (match scores) for that specific batsman.
    batsman_check=batsman_run[batsman_run.batsman==name]
    # This line re-indexes the batsman_check DataFrame. Instead of using default or original indices, it assigns a sequential index starting from 1.
    batsman_check.index = np.arange(1, len(batsman_check) + 1)
    x=batsman_check.index
    y=batsman_check.Runs
    plt.bar(x,y)
plt.legend(batsman_list_req,prop={'size':20})
plt.title("Innings Total across all Seasons- 2008-2019",fontsize=60)
plt.xlabel("Total Matches Played",fontsize=30)
plt.ylabel("Runs Scored in a Match",fontsize=30)
plt.show()

"""# Observation
Although the analysis can be varied if we enter the names of different players in the list- We have listed the 3 Captains of Indian Cricket- Sourav Ganguly, MS Dhoni and Virat Kohli, and monitored their batting performances. As clearly evident, MSD and Kohli have played much more than Ganguly, as Ganguly had taken a retirement much earlier. Also during the initial stages of IPL, Ganguly had a better performance matrix as compared to the rest- which eventually decreased to the point, where he retired from the game. Kohli and Dhoni have played comparable number of matches, with Kohli being a better performer. This also indicates his development and consistency in the Tournament.

# Batsman innings wise performance against Opposition Team, The list of scores in individual matches and Economy rates of bowlers against the Batsman from the opposition Team.
"""

batsman_list_req=['V Kohli']
opposition_team='Kolkata Knight Riders'
ball_limit=12
cond_1_1=file.batsman.isin(batsman_list_req)
cond_1_2=file.bowling_team==opposition_team
batsman_team=file[(cond_1_1) & (cond_1_2)]
# here we are grouping by match id, batsman and bowling team and total runs of the batsman
batsman_team_run=batsman_team.groupby(['match_id','batsman','bowling_team']).apply(lambda x:np.sum(x['batsman_runs'])).reset_index(name='Runs')
# grouping by bowlers and the total runs conceeded by the bowlers
bowling_runs=batsman_team.groupby('bowler').apply(lambda x:np.sum(x['total_runs'])).reset_index(name='Runs Conceeded')
bowling_balls=batsman_team.groupby('bowler').count()
bowled_balls=bowling_balls['ball'].reset_index(name='Balls Bowled')
bowled_balls_limit=bowled_balls[bowled_balls['Balls Bowled']>=ball_limit]
# Merges the Runs Conceeded and Balls Bowled for the qualified bowlers.
bowler_stats=pd.merge(bowling_runs,bowled_balls_limit,left_on='bowler',right_on='bowler',how='inner')
bowler_economy_rate=bowler_stats.groupby(['bowler','Balls Bowled']).apply(lambda x:(((x['Runs Conceeded'])/(x['Balls Bowled']))*6)).reset_index(name='Economy Rate')
bowler_best_to_worst_1=bowler_economy_rate.sort_values(by='Economy Rate',ascending=True)
bowler_best_to_worst=bowler_best_to_worst_1.loc[:,['bowler','Balls Bowled','Economy Rate']]
plt.figure(figsize=(30,10))
batsman_team_run.index = np.arange(1, len(batsman_team_run) + 1)
x=batsman_team_run.index
y=batsman_team_run.Runs
plt.bar(x,y)
plt.plot(x,y,'r')
plt.title("{} innings wise score against {} across- 2008-2019".format(batsman_list_req[0],opposition_team),fontsize=30)
plt.xlabel("Total Matches Played",fontsize=30)
plt.ylabel("Runs Scored in a Match",fontsize=30)
plt.legend(['Runs'],prop={'size':30})
plt.show()
print('The runs scored in matches: \n',y)
print('---------------------------------------------------------------------------------------------')
print('The Economy rate of the various bowlers of {} against the {} (best to worst)\n'.format(opposition_team,batsman_list_req[0]),bowler_best_to_worst)

"""# Observation
The Overall improvement of Virat Kohli as a Batsman can be seen in this chart. His performnace has clearly improved over time and age. Also from the given list of Bowlers, we can see Kohli has played exceptionally well against fast bowlers of the recent times, and had the lowest hittings for Slow pacers or Spinners- while in his early days.

#Additional Tip:
As per the Current Team, Kolkata Knight Riders should try to restrict Kohli with their options of Spinners and Slow Pacers. Fast Bowlers would be a risk factor with Kohli on strike!

# Team wise Analysis

#Innings wise batting average of the Teams
"""

first_innins_run=file[file['inning']==1]
team_innings_run=first_innins_run.groupby(['batting_team','match_id']).apply(lambda x:np.sum(x['total_runs'])).reset_index(name='Innings Total')
team_innings_avg=team_innings_run.groupby('batting_team').apply(lambda x:np.mean(x['Innings Total'])).reset_index(name='Innings Average')
plt.plot(team_innings_avg['batting_team'],team_innings_avg['Innings Average'],'b')
second_innings_run=file[file['inning']==2]
team_innings_run=second_innings_run.groupby(['batting_team','match_id']).apply(lambda x:np.sum(x['total_runs'])).reset_index(name='Innings Total')
team_innings_avg=team_innings_run.groupby('batting_team').apply(lambda x:np.mean(x['Innings Total'])).reset_index(name='Innings Average')
plt.plot(team_innings_avg['batting_team'],team_innings_avg['Innings Average'],'r')
plt.xticks(rotation=90)
plt.xlabel('IPL Teams',size=15)
plt.ylabel('Innings Average',size=15)
plt.title('Team wise Batting Average in IPL- Seasons 2008-2019',size=20)

"""# Innings wise bowling average of the Teams"""

first_innings_score=file[file['inning']==1]
team_innings_score=first_innings_score.groupby(['bowling_team','match_id']).apply(lambda x:np.sum(x['total_runs'])).reset_index(name='Innings Total')
team_innings_score_avg=team_innings_score.groupby('bowling_team').apply(lambda x:np.mean(x['Innings Total'])).reset_index(name='Innings Average')
plt.plot(team_innings_score_avg['bowling_team'],team_innings_score_avg['Innings Average'],'b')
second_innins_score=file[file['inning']==2]
team_innings_second_score=second_innins_score.groupby(['bowling_team','match_id']).apply(lambda x:np.sum(x['total_runs'])).reset_index(name='Innings Total')
team_second_innings_score_avg=team_innings_second_score.groupby('bowling_team').apply(lambda x:np.mean(x['Innings Total'])).reset_index(name='Innings Average')
plt.plot(team_second_innings_score_avg['bowling_team'],team_second_innings_score_avg['Innings Average'],'r')
plt.xticks(rotation=90)
plt.legend(['First Innings','Second Innings'],prop={'size':10})
plt.xlabel('IPL Teams',size=15)
plt.ylabel('Innings Average',size=15)
plt.title('Team wise Bowling Average in IPL- Seasons 2008-2019',size=20)

"""#Observation:
One distinct observation that we have seen in this case is the second innings Batting and Bowling averages are less as compared to the firts innings

# Win by Runs/Win by Wickets- Team wise Average
"""

win_runs=file1.groupby('winner').apply(lambda x:np.average(x['win_by_runs'])).reset_index(name='Win By Runs Average')
win_wickets=file1.groupby('winner').apply(lambda x:np.average(x['win_by_wickets'])).reset_index(name='Win By Wickets Average')
plt.figure(figsize=(7,7))
plt.plot(win_runs['winner'],win_runs['Win By Runs Average'],color='b')
plt.plot(win_wickets['winner'],win_wickets['Win By Wickets Average'],color='r')
plt.xlabel('Teams',size=15)
plt.xticks(rotation=90)
plt.ylabel('Winning Metrics',size=15)
plt.legend(['Win by Runs','Win by Wickets'])
plt.title('Teams Average winning by Runs/Wickets Summary')

"""# Observation
While most teams have won matches with an average of 10+ runs- only 2 teams have shown values which are less than 5- Gujrat Lions and Kochi Tuskers Kerela. These teams have participated in limited seasons, and their results have not been succesful. But on a surprising note- they have won matches with an average wicket of 5+- which is a good sign in terms of the bowling attack of the team.

# Head to Head Match Analysis between the Teams of IPL
PS. We have only kept the teams that are currently existing in the IPL'20. The Teams which had been a part of the Tournament previously and is not existing anymore- have been excluded- since their contribution would not be significant anymore
"""

Current_teams=['Chennai Super Kings','Mumbai Indians','Rajasthan Royals','Delhi Capitals','Sunrisers Hyderabad','Kolkata Knight Riders','Royal Challengers Bangalore','Kings XI Punjab']
team_1_filter=file1[file1.team1.isin(Current_teams)]
team_2_filter=team_1_filter[team_1_filter.team2.isin(Current_teams)]
teams_filter=team_2_filter[team_2_filter.winner.isin(Current_teams)]
head_to_head_matches=teams_filter.groupby(['team1','team2','winner']).apply(lambda x:x['winner'].count()).reset_index(name='Winning Counts')
head_to_head_matches['Game']=head_to_head_matches['team1']+' vs. '+head_to_head_matches['team2']
head_to_head_matches.loc[:,['Game','winner','Winning Counts']]
heatmap1_data = pd.pivot_table(head_to_head_matches, values='Winning Counts',
                     index=['Game'],
                     columns='winner')
fig = plt.figure()
fig, ax = plt.subplots(1,1, figsize=(5,15))
g=sns.heatmap(heatmap1_data,annot=True, cmap="YlGnBu",fmt='g')
ax.set_title('The Head-to-Head Performace Matrix of Teams in IPL',size=20)
ax.set_xlabel('IPL Teams',size=15)
ax.set_ylabel('Match',size=15)

"""# Team wise winning Performance at Venues"""

venue_win=file1.groupby(['venue','winner']).apply(lambda x:x['winner'].count()).reset_index(name='Match Wins')
venue_win_pvt=pd.pivot(venue_win,values='Match Wins',index='venue',columns='winner')
venue_win_pvt.replace(np.nan,0)
plt.figure(figsize=(20,10))
htmp=sns.heatmap(venue_win_pvt,annot=True,fmt='g',cmap='PuBuGn')
plt.xlabel('Teams',size=25)
plt.ylabel('Venues',size=25)
plt.title('Team wise wins at the Venues',size=45)

"""# Observation
The blue and green highlights are expected for the particular teams at the venues- For e.g. Chennai Super Kings at M.A. Chidambaram, Kolkata Knight Riders at Eden Gardens and Mumbai Indians at Wankhede Stadium-since the Venues being located at their home stadium, they have played more number of matches in that place. And since, more the number of games being played, more will obviously be the chances of winnings at the particular venue. But ignoring those, ie, when considering a teams capability to perform in the away matches, we see Mumbai Indians and Chennai Super Kings have shown very good performances in different venues, and that too multiple times. Undoubtedly, they have been the most succesful teams in the history of the tournament.

# Venue wise Best Performers

Note: For Venues, where more than one players have received the "Man of the Match" award maximum times, we present both the player in the analysis.
"""

venue_potm=file1.groupby(['venue','player_of_match']).apply(lambda x:x['player_of_match'].count()).reset_index(name='potm_Winner')
venue_potm_sort=venue_potm.sort_values(by=['venue','potm_Winner'],ascending=[True,False])
venue_potm_count_max=venue_potm_sort.groupby(['venue']).apply(lambda x:np.max(x['potm_Winner'])).reset_index(name='potm_Winner')
venue_best=pd.merge(venue_potm,venue_potm_count_max,how='inner',left_on=['venue','potm_Winner'],right_on=['venue','potm_Winner'])
venue_best_multiple_pivot=pd.pivot(venue_best,values='potm_Winner',index='player_of_match',columns='venue')
plt.figure(figsize=(10,25))
sns.heatmap(venue_best_multiple_pivot,annot=True,fmt='g',cmap='Wistia')
plt.xlabel('IPL Venues',size=25)
plt.ylabel('Players',size=25)
plt.title('Players with the Best Performance at Venues',size=25)

"""# Observation
Similar to the Team performances, Players have won more number of "Man of the Match" Trophies at their Home Ground. But some Players like AB de Villiers, Chris Gayle and MS Dhoni have performed significantly well in away Grounds as well.

This metrics shows the reliability of a player when they are playing the game- irrespective of Home/Away Psychology. They can be relied upon as the key players in the team to perform.

# The Toss Decisions taken by Venue Heatmap-in IPL
"""

venue_toss=teams_filter.groupby(['venue','toss_decision']).apply(lambda x:x['toss_decision'].count()).reset_index(name='Toss Decision Counts')
heatmap2_data = pd.pivot_table(venue_toss, values='Toss Decision Counts',
                     index=['venue'],
                     columns='toss_decision')
fig = plt.figure()
fig, ax = plt.subplots(1,1, figsize=(5,15))
g=sns.heatmap(heatmap2_data,annot=True, cmap="Blues",fmt='g')
g.xaxis.set_ticks_position("top")
ax.set_title('The Toss Decisions taken by Venue Heatmap-in IPL',size=20)

"""# Analyzing the Impact of Toss- The team winning Toss winning/losing the match- Venue and decision level analysis"""

venue_toss_result=teams_filter.groupby(['venue','toss_decision']).apply(lambda x:np.sum(np.where(x['toss_winner']==x['winner'],1,0))).reset_index(name='Toss Winner Wins Match')
merged_venue_data=pd.merge(venue_toss_result,venue_toss,how='inner',left_on=['venue','toss_decision'],right_on=['venue','toss_decision'])
merged_venue_data['Toss Winner Lose Match']=merged_venue_data['Toss Decision Counts']-merged_venue_data['Toss Winner Wins Match']
merged_data_arranged=merged_venue_data.loc[:,['venue','toss_decision','Toss Decision Counts','Toss Winner Wins Match','Toss Winner Lose Match']]
merged_data_arranged

"""# Observation:
As we can see in the data above, teams that have decided to field first, have won more number of matches in most of the fields. Although this is a completely data viewed analogy, The above represenattaion is not quite pleasing. Hence we have plotted a Heatmap below to understand the impact of Toss- and the decision chosen at each venue.

# Heatmap representation of the Win/Loss Analysis by Venue and Toss Decision
"""

heatmap3_data = pd.pivot_table(merged_venue_data, values=['Toss Winner Wins Match','Toss Winner Lose Match'],
                     index=['venue'],
                     columns='toss_decision')
fig=plt.figure()
fig,ax1=plt.subplots(1,1,figsize=(8,20))
g=sns.heatmap(heatmap3_data,annot=True,cmap='YlOrBr',fmt='g')
g.xaxis.set_ticks_position("top")
g.set_xticklabels(['Won Toss, Bat First- Match Lost','Won Toss, Field First- Match Lost','Won Toss, Bat First- Match Won','Won Toss, Field First- Match Won'],rotation=90)
g.set_xlabel('Toss Winner- Match Win vs Loss Heatmap',size=15)
g.set_ylabel('Stadium',size=20)

"""# Observation:
Indeed we have noticed that teams fielding first have won more number of matches in the following Stadiums- Chinnawamy and Eden Gardens. One of the most predominating factors in this regards is the spinner friendly pitches in these grounds, as well as the close proximity to the oceans, which induce rains and overcast conditions- helping the fielding teams to restrict the batting Teams.
"""