# The Brief
```Build a small Python pipeline that fetches hourly weather forecasts, transforms them, and stores them in SQLite. Bring your code to the interview so we can run it together and discuss your decisions.```

# My Interpretation of the Brief
`small Python pipeline` - python script which runs and stores results on the local machine. Repo structure to follow a standard installable repo (src folder) version controlled with git.

`fetches hourly weather forecasts` - Repo should be agnostic about how it fetches weather reports but declarative on what information is necessary to capture. 

`stores them in SQLite` - create or update a locally-stored sqlite3 binary file.

