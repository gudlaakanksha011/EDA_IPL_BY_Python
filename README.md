# Exploratory Data Analysis (EDA) of IPL (2008–2019)

This repository contains a comprehensive Exploratory Data Analysis of the Indian Premier League (IPL) using Python. The analysis spans seasons from 2008 to 2019, utilizing ball-by-ball delivery data and match-level statistics to uncover trends in player performances, team strategies, and venue impacts.

## Project Overview
The primary goal of this notebook is to derive actionable insights from historical IPL data. The analysis covers:

Venue Statistics: Identifying the most frequented cities and stadiums.

Player Performance: Top run-scorers, wicket-takers, and best individual match performances.

All-Rounder Metrics: A custom scoring system to rank players based on batting, bowling, and fielding contributions.

Team Dynamics: Head-to-head records, winning trends by venue, and innings-wise scoring averages.

Toss Impact: Analyzing how toss decisions (bat/field) influence match outcomes across different stadiums.

## Features & Analysis Sections
### 1. Data Cleaning
Standardizes team names (e.g., merging 'Rising Pune Supergiants' variants).

Normalizes venue names to ensure consistency across different seasons.

### 2. Player Level Insights
Batting: Analysis of top 10 batsmen and strike rate analysis for players with over 1,000 runs.

Bowling: Evaluation of top wicket-takers and economy rates for bowlers with over 1,000 deliveries.

Fielding: Ranking the best fielders based on catches, run-outs, and stumpings.

Match Performance: Scatter plots comparing strike rates vs. runs in top-tier individual innings.

### 3. Team & Venue Analysis
Innings Comparison: Comparative analysis of average scores in the 1st vs. 2nd innings.

Head-to-Head: A heatmap matrix showing the win-loss records between the currently active IPL teams.

Home Advantage: Visualizing team success rates at their respective home grounds vs. away venues.

### 4. Toss & Strategy
Decision Trends: Heatmaps showing the preference for batting or fielding at specific stadiums.

Win Probability: A detailed breakdown of "Toss Winner - Match Winner" statistics.

## Technology Stack
Data Manipulation: pandas, numpy

Visualization: matplotlib, seaborn

Interactive Graphics: plotly.express, plotly.graph_objects


## Summary:

Conclusion: We have now come to the point where we summarize out findings. We shall be providing them in the below points:

The Tournament has shown a slight favourism towards the winning Teams. What I mean to say is Stadiums like Chinnaswamy, Eden Gardens, Wankhede etc have hosted huge number of games. Now obviously this factor adds an edge to the home teams for these stadiums- and indeed they have been the most succesful teams in the history of the Tournament- Chennia Super Kings, Kolkata Knight Riders, Mumbai Indians etc. Although this is not the prime factor, yet has a weightage.
Multiple players who could have been a good potential to the world of Cricket- have got very less appearence opportunities, or have been dropped due to a few inconsistent performances. We often come across news of players in the Indian Premier League, who have left the game of cricket and resorted to means to support their families.
Since Each Team gets an opportunity to Play atleast 7 matches in their Home Ground, most teams have also won the highest number of their wins in their Home Grounds. But Teams like Mumbai Indians and Chennai Super Kings have performed really well at away grounds too. This constitutes one of the major reasons, as to why these teams have been the most succesful in the IPL History.
The Batting and Bowling Averages of most of teams are better in the First innings-as compared to the second innings.
