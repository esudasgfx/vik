from viktor import ViktorApp
from viktor.views import ViewSet, Chat, PlotlyView
from app.controller import Controller

class App(ViktorApp):
    name = "vik"
    description = "Analyze P&ID drawings using Google Gemini"
    version = "1.0.0"

    # DELETE the entire 'class Parametrization' block from here. 
    # The Controller handles it.

    class Views(ViewSet):
        chat = Chat("Chat with the Drawing", controller=Controller)
        plot = PlotlyView("Detection Results", controller=Controller)