<<<<<<< HEAD
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier

data_dict = pickle.load(open("data.pickle", "rb"))

data = np.asarray(data_dict["data"])
labels = np.asarray(data_dict["labels"])

model = RandomForestClassifier(n_estimators=200)
model.fit(data, labels)

pickle.dump({"model": model}, open("model.p", "wb"))

print("✅ Model trained")
=======
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier

data_dict = pickle.load(open("data.pickle", "rb"))

data = np.asarray(data_dict["data"])
labels = np.asarray(data_dict["labels"])

model = RandomForestClassifier(n_estimators=200)
model.fit(data, labels)

pickle.dump({"model": model}, open("model.p", "wb"))

print("✅ Model trained")
>>>>>>> 05783375ae720090d58d3c4da54f8786eaf6777a
