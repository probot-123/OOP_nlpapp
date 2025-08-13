import nlpcloud

class API:

    def sentiment_analysis(self,text):
     client = nlpcloud.Client("finetuned-llama-3-70b", "YOUR_API_KEY", gpu=True)
     response=client.sentiment(text,target="NLP Cloud")
     return response
     
     