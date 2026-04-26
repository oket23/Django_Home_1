from django.http import HttpResponse
from datetime import datetime, date, timedelta


def current_datetime(request):
    now = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    html = f"<html><body><h1>Поточна дата та час:</h1><p>{now}</p></body></html>"
    return HttpResponse(html)


def multiplication_table(request):
    html = "<html><body style='font-family: sans-serif;'><h1>Таблиця множення</h1>"
    html += "<table border='1' style='border-collapse: collapse; text-align: center;'>"

    for i in range(1, 11):
        html += "<tr>"
        for j in range(1, 11):
            if i == 1 or j == 1:
                html += f"<th style='padding: 10px; background-color: #f2f2f2;'>{i * j}</th>"
            else:
                html += f"<td style='padding: 10px;'>{i * j}</td>"
        html += "</tr>"

    html += "</table></body></html>"
    return HttpResponse(html)


def programmers_day(request):
    current_year = date.today().year
    prog_day = date(current_year, 1, 1) + timedelta(days=255)

    html = f"""
    <html>
    <body>
        <h1>День програміста у {current_year} році</h1>
        <p>Свято припадає на: <strong>{prog_day.strftime('%d.%m.%Y')}</strong></p>
    </body>
    </html>
    """
    return HttpResponse(html)