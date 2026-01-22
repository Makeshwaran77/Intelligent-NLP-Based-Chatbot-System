import json,pickle,nltk
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
nltk.download('punkt'); nltk.download('wordnet')
lemmatizer=WordNetLemmatizer()
data=json.load(open('intents.json'))
corpus=[]; labels=[]
for i in data['intents']:
    for p in i['patterns']:
        corpus.append(p.lower())
        labels.append(i['tag'])
vec=CountVectorizer()
X=vec.fit_transform(corpus)
model=MultinomialNB()
model.fit(X,labels)
pickle.dump(model,open('model.pkl','wb'))
pickle.dump(vec,open('vectorizer.pkl','wb'))
print("Training done")