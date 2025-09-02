from django.shortcuts import render
from django.http import HttpResponse

def main(reqvest):
    return HttpResponse("Добро пожаловать на мой сайт!")

def about(reqvest):
    return HttpResponse("<h6>Меня зовут Зарайский Дмитрий Леонидович</h6>")

def contacts(reqvest):
    return HttpResponse("мой телефон для связи 89270126226 и эл.почта fitform163@mail.ru")

def users(reqvest, username, article_id):
    return HttpResponse(
        """
        Привет {username} , для тябя выводится статья № {article_id}
        """
        )

