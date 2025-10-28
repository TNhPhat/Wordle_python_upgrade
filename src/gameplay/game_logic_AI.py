import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pygame
import random
import google.generativeai as genai
from google.generativeai.types import GenerateContentResponse
from sentence_transformers import SentenceTransformer, util
import requests
from environment.setttings import PROCESSED_WORDLIST_PATH

class game_process(): 
    def __init__(self):
        self.word_chosen = ""
        self.meaning = ""
        try:
            self.score_model = SentenceTransformer("models\models--sentence-transformers--all-MiniLM-L6-v2\snapshots\c9745ed1d9f207416be6d2e6f8de32d1f16199bf")
        except Exception:
            print("Model not found locally — downloading from Hugging Face...")
            self.score_model = SentenceTransformer("all-MiniLM-L6-v2", cache_folder="./models")
        genai.configure(api_key="AIzaSyBE_lzYFbu8sZO2miJmBBKgVrJECvtvqV8")
        self.suggestion_model = genai.GenerativeModel("gemini-2.5-flash")

    def get_word(self):
        return self.word_chosen
    
    def get_meaning(self):
        return self.meaning

    def random_word(self):
        f = open(PROCESSED_WORDLIST_PATH,"r")
        number_of_word = len(f.readlines())
        word_index = random.randint(0,number_of_word - 1)
        tmp = 0
        f.seek(0)
        for line in f:
            word = line.strip()
            if tmp == word_index:
                self.word_chosen = word.lower()
                break
            tmp+=1
        f.close()
        self.meaning = self.get_word_definition(self.word_chosen)
        if self.meaning == None or not (self.meaning):
            self.random_word()

    def get_word_definition(self,word):
        url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
        res = requests.get(url)
        if res.status_code != 200:
            return None
        data = res.json()[0]
        meaning = data["meanings"][0]["definitions"][0]["definition"]
        return meaning
    
    def get_similarity_score(self,user_input):
        emb1 = self.score_model.encode(user_input, convert_to_tensor=True)
        emb2 = self.score_model.encode(self.meaning, convert_to_tensor=True)
        return float(util.cos_sim(emb1, emb2))

    def AI_hint(self, user_ans):
        prompt = f"""
        The word is '{self.word_chosen}'.
        User wrote: "{user_ans}".
        The correct meaning is "{self.meaning}".
        Give a short feedback and hint the user sentence to make it closer to the true meaning. The hint should hide the meaning of word. Use only unicode letter
        """
        response = self.suggestion_model.generate_content(prompt)
        return response.text.strip()




