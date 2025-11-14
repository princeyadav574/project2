import pandas as pd
#print(pd.DataFrame())
di={"name":["varun","prince","nitin"],
    "roll_no":[1,2,3],
    "banch":["ETCE","electrical","cse"]}
s1 = pd.DataFrame(di,[1,2,3])
print(s1)
s1.to_csv("my data.csv")
print(s1)


