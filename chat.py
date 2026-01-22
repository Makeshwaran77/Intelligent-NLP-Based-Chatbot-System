import pickle,random,json,nltk
nltk.download('punkt')
model=pickle.load(open('model.pkl','rb'))
vec=pickle.load(open('vectorizer.pkl','rb'))
data=json.load(open('intents.json'))
while True:
    msg=input("You: ")
    if msg=='quit': break
    X=vec.transform([msg.lower()])
    tag=model.predict(X)[0]
    for i in data['intents']:
        if i['tag']==tag:
            print("Bot:",random.choice(i['responses']))