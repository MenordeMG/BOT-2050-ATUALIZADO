import datetime
import requests
import telebot
import pwinput
import time
import json
import csv
import os
from dotenv import load_dotenv

#                  .....................ALQUIMISTA.......................

class WebScraper:

    def __init__(self):
        self.game = "Blaze Double"
        self.token =   # config
        self.chat_id =  # config ALQUIMISTA
        self.url_API = "https://blaze.bet.br/api/singleplayer-originals/originals/roulette_games/recent/1"
        self.link = "[Clique aqui!] (blaze.com)"
        self.protection = False
        self.gales = 1
        self.win_results = 0
        self.branco_results = 0
        self.loss_results = 0
        self.max_hate = 0
        self.win_hate = 0
        self.count = 0
        self.analisar = True
        self.direction_color = "None"
        self.message_delete = False
        self.bot = telebot.TeleBot(token=self.token, parse_mode="MARKDOWN", disable_web_page_preview=True)
        self.date_now = str(datetime.datetime.now().strftime("%d/%m/%Y"))
        self.check_date = self.date_now
        self.banca = 100
        self.aposta = 5
        self.casas = 0
        self.count_sg = 0
        self.count_g1 = 0
        self.count_g2 = 0
        self.count_loss = 0
        self.pos_loss = 1
        self.pos_win = 1
        self.count_win = 0

    def restart(self):
        if self.date_now != self.check_date:
            print("Reiniciando bot!")
            self.check_date = self.date_now

            self.bot.send_sticker(
                self.chat_id,
                sticker="CAACAgEAAxkBAAEBbJJjXNcB92-_4vp2v0B3Plp9FONrDwACvgEAAsFWwUVjxQN4wmmSBCoE",
            )
            self.results()

            # ZERA OS RESULTADOS
            self.win_results = 0
            self.loss_results = 0
            self.branco_results = 0
            self.max_hate = 0
            self.win_hate = 0
            time.sleep(10)

            self.bot.send_sticker(
                self.chat_id,
                sticker="CAACAgEAAxkBAAEBPQZi-ziImRgbjqbDkPduogMKzv0zFgACbAQAAl4ByUUIjW-sdJsr6CkE",
            )
            self.results()
            return True
        else:
            return False

    def results(self):

        if self.win_results + self.branco_results + self.loss_results != 0:
            a = (
                    100
                    / (self.win_results + self.branco_results + self.loss_results)
                    * (self.win_results + self.branco_results)
            )
        else:
            a = 0
        self.win_hate = f"{a:,.2f}%"

        self.bot.send_message(chat_id=self.chat_id, text=(f"""

    ► PLACAR = ✅{self.win_results} | ⚪️{self.branco_results} | 🚫{self.loss_results} 
    ► Consecutivas = {self.max_hate}
    ► Assertividade = {self.win_hate}
    ► BANCA ATUAL = {self.banca}
    ► SG = {self.count_sg}  G1 =  {self.count_g1}   G2 = {self.count_g2}


        """))
        return

    def alert_sinal(self):
        message_id = self.bot.send_message(
            self.chat_id,
            text="""
⚠️ ALERTA POSSIVEL SINAL!!!
""",
        ).message_id
        self.message_ids = message_id
        self.message_delete = True
        return

    def alert_gale(self, argum):
        if argum == self.pos_win:
            self.message_ids = self.bot.send_message(
                self.chat_id, text=f"""⚠️ Vamos para o {self.count}ª GALE""").message_id

            self.message_delete = True
            return

    def delete(self):
        if self.message_delete == True:
            self.bot.delete_message(chat_id=self.chat_id, message_id=self.message_ids)
            self.message_delete = False

    def send_sinal(self, argum):
        if argum == self.pos_win:
            self.analisar = False
            self.bot.send_message(chat_id=self.chat_id, text=(f"""
    🎲 **ENTRADA CONFIRMADA!**
    🎰 Apostar no {self.direction_color} + ⚪️
    🔁 Fazer até {self.gales} gales

    📱 *{self.game}* 

    """))

        return

    def banca(self):

        if self.count == 0:
            self.banca = self.banca + 5
            self.bot.send_message(chat_id=self.chat_id, text=(f""" SUA BANCA É DE {self.banca} """))

        elif self.count == 2:
            self.banca = self.banca + 10
            self.bot.send_message(chat_id=self.chat_id, text=(f""" SUA BANCA É DE {self.banca} """))

        elif self.count == 3:
            self.banca = self.banca + 30
            self.bot.send_message(chat_id=self.chat_id, text=(f""" SUA BANCA É DE {self.banca} """))

    def martingale(self, result):

        if result == "WIN" and self.count_win == self.pos_win:

            self.win_results += 1
            self.max_hate += 1
            self.count_win = 0
            # self.bot.send_sticker(self.chat_id, sticker='CAACAgEAAxkBAAEBuhtkFBbPbho5iUL3Cw0Zs2WBNdupaAACQgQAAnQVwEe3Q77HvZ8W3y8E')
            self.bot.send_message(chat_id=self.chat_id, text=(f"""✅✅✅ WIN NO GALE  {self.count} ✅✅✅"""))
            #            self.banca = self.banca+50
            #            text=(f"""✅✅✅ WIN NO GALE  {self.count} ✅✅✅""")
            self.results()
            print('WIN')

        elif result == "WIN":
            print(f"WIN")
            self.count_win += 1

            #       self.count_loss=0

        if result == "LOSS":
            self.count += 1

            if result == "LOSS" and self.count_win == self.pos_win and self.count > self.gales:
                self.loss_results += 1
                self.max_hate = 0
                self.count_win = 0
                # self.bot.send_sticker(self.chat_id, sticker='CAACAgEAAxkBAAEBuh9kFBbVKxciIe1RKvDQBeDu8WfhFAACXwIAAq-xwEfpc4OHHyAliS8E')
                self.bot.send_message(chat_id=self.chat_id, text=(f"""🚫🚫🚫 LOSS 🚫🚫🚫"""))
                #                self.banca=self.banca-400
                self.results()
                print('LOSS')

            elif self.count > self.gales:
                self.count_win = 0
                print(f'JA SAO {self.count_loss} LOSS ATE AGORA')
                print(f"LOSS")



            else:
                print(f"Vamos para o {self.count}ª gale!")
                self.alert_gale(self.count_win)
                return

        elif result == "BRANCO":

            print(f"BRANCO")
            self.branco_results += 1
            self.max_hate += 1
            # self.bot.send_sticker(self.chat_id, sticker='CAACAgEAAxkBAAEBuiNkFBbYDjGessfawWa3v9i4Kj35sgACQAUAAmq0wEejZcySuMSbsC8E')
            # self.bot.send_message(chat_id=self.chat_id, text=(f"""✅✅✅ BRANCO ✅✅ no gale{self.count}✅"""))
        # self.count_loss = 0
        self.count = 0
        self.analisar = True

        # self.results()
        self.restart()
        return

    def check_results(self, results):
        if results == "B" and self.protection == True:
            self.martingale("BRANCO")
            return
        elif results == "B" and self.protection == False:
            self.martingale("LOSS")
            return

        if results == "B" and self.direction_color == "⚪️":
            self.martingale("EMPATE")
            return

        elif results != "B" and self.direction_color == "⚪️":
            self.martingale("LOSS")
            return

        if results == "V" and self.direction_color == "🔴":
            self.martingale("WIN")
            return
        elif results == "V" and self.direction_color == "⚫️":
            self.martingale("LOSS")
            return

        if results == "P" and self.direction_color == "⚫️":
            self.martingale("WIN")
            return
        elif results == "P" and self.direction_color == "🔴":
            self.martingale("LOSS")
            return

    def start(self):
        check = []
        while True:

            try:
                self.date_now = str(datetime.datetime.now().strftime("%d/%m/%Y"))

                results = []
                time.sleep(1)

                response = requests.get(self.url_API)
                json_data = json.loads(response.text)

                for i in json_data:
                    results.append(i['roll'])

                if check != results:
                    check = results
                    self.delete()
                    self.estrategy(results)



            except Exception as e:
                print("ERROR - 404!", e)
                continue

    def estrategy(self, results):
        finalnum = results
        finalcor = []

        for i in results:
            if i >= 1 and i <= 7:
                finalcor.append("V")
            elif i >= 8 and i <= 14:
                finalcor.append("P")
            else:
                finalcor.append("B")

        print(finalnum[0:10])
        print(finalcor[0:10])

        if finalnum[0] != 0:

            self.casas += 1
            message_ids = self.bot.send_message(chat_id=self.chat_id,
                                                text=(f"""JA SÃO {self.casas} SEM BRANCO""")).message_id
            time.sleep(9)
            self.bot.delete_message(chat_id=self.chat_id, message_id=message_ids)

        else:
            self.casas = 0

        if self.analisar == False:
            self.check_results(finalcor[0])
            return

        # EDITAR ESTRATÉGIAS
        elif self.analisar == True:
            # ESTRATÉGIAS COM BASE NO CSV
            with open("G1.csv", newline="") as f:
                reader = csv.reader(f)

                ESTRATEGIAS = []

                for row in reader:
                    string = str(row[0])
                    split_string = string.split("=")

                    lista = split_string[0].split("-")
                    aposta = list(split_string[1])

                    count = 0
                    sinal = True
                    estrategias = lista[::-1]

                    for i in estrategias:
                        if i == "X" or i == finalcor[count] or i == str(finalnum[count]):
                            pass
                        else:
                            sinal = False

                        count += 1

                    if sinal == True:

                        if aposta[0] == "P":
                            self.direction_color = "⚫️"
                        elif aposta[0] == "V":
                            self.direction_color = "🔴"
                        elif aposta[0] == "B":
                            self.direction_color = "⚪️"
                        elif self.casas > 19:
                            self.direction_color = "⚪️"

                        print("Sinal encontrado", estrategias, self.direction_color)
                        if self.count_win == self.pos_win:
                            self.send_sinal(self.pos_win)
                        else:
                            self.analisar = False

                        return

                    count = 0
                    alerta = False
                    alertas = estrategias[1:]

                    for i in alertas:
                        if i == "X" or i == finalcor[count] or i == str(finalnum[count]):
                            pass
                        else:
                            alerta = True
                        count += 1

                    if alerta == True:
                        print("ALERTA POSSIVEL SINAL")
                        self.alert_sinal()
                        return


scraper = WebScraper()
scraper.start()