# What is? #
This will basically be a collection of auxilliary codes for data anaylsis to be used for machine learning.
All auxiliaries should go in this repo to avoid confusion/loss
+ Traffic Volume Scraper

## Traffic Volume Scraper ##
The scraper in FDOTScaper will search and parse the FDOT data, I'm working to extend the script so that it queries for all the stations in florida.
Syntaxes
```
python scraper.py
python scraper.py <county number> <station string>
```

## Display ##

There are a couple methods to display the data.

### DisplayData.py ###
You can visually see a subsection of data generated from the Traffic Volume Scraper
```
python displayData.py <excel file of data>
```

### Heat Map ###
In display, there's an html for a heat map. This will be modified for the data generated from the website
