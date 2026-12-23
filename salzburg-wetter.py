"""Erzeugt ein Monatsdiagramm für Salzburg-Flughafen. Aufruf: python salzburg-wetter.py 0926"""
import argparse
import calendar
import json
import re
from datetime import date, timedelta
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen

from reportlab.lib import colors
from reportlab.pdfgen import canvas

API = "https://dataset.api.hub.geosphere.at/v1/station/historical/klima-v2-1d"
STATION = "6300"


def parse_month(value):
    if not re.fullmatch(r"(0[1-9]|1[0-2])[0-9]{2}", value):
        raise argparse.ArgumentTypeError("Monat und Jahr als MMJJ angeben, z. B. 0926.")
    return date(2000 + int(value[2:]), int(value[:2]), 1)


def load_values(start, end):
    query = urlencode({
        "station_ids": STATION,
        "parameters": "tlmax,tlmin",
        "start": start.isoformat() + "T00:00:00Z",
        "end": end.isoformat() + "T23:59:59Z",
    })
    with urlopen(f"{API}?{query}", timeout=30) as response:
        data = json.load(response)
    parameters = data["features"][0]["properties"]["parameters"]
    rows = {}
    for timestamp, high, low in zip(
        data["timestamps"], parameters["tlmax"]["data"], parameters["tlmin"]["data"], strict=True
    ):
        day = date.fromisoformat(timestamp[:10])
        if start <= day <= end:
            rows[day.day] = (high, low)
    return rows


def draw_pdf(output, start, end, days, rows):
    values = [value for pair in rows.values() for value in pair if value is not None]
    if not values:
        raise ValueError("Für diesen Zeitraum wurden keine Messwerte geliefert.")

    pdf = canvas.Canvas(str(output), pagesize=(595, 842))
    pdf.setTitle(f"Salzburg-Flughafen | {start:%m/%Y}")
    pdf.setFont("Helvetica-Bold", 21)
    pdf.drawString(46, 792, f"Salzburg-Flughafen | {start:%m/%Y}")
    pdf.setFont("Helvetica", 10)
    pdf.drawString(46, 768, f"Tageswerte in °C | {start:%d.%m.%Y} bis {end:%d.%m.%Y}")

    lower = min(values) - 1
    upper = max(values) + 1

    def x(day):
        return 66 + (day - 1) * 472 / (days - 1)

    def y(value):
        return 553 + (value - lower) * 160 / (upper - lower)

    for tick in range(6):
        value = lower + tick * (upper - lower) / 5
        pdf.setStrokeColor(colors.HexColor("#e2e8f0"))
        pdf.line(66, y(value), 538, y(value))
        pdf.setFont("Helvetica", 8)
        pdf.drawRightString(60, y(value) - 3, f"{value:.1f}")
    for day in range(1, days + 1):
        pdf.drawCentredString(x(day), 539, str(day))

    for column, shade, label, legend_x in [
        (0, "#c2410c", "Tageshöchstwert", 66),
        (1, "#2563eb", "Tagestiefstwert", 240),
    ]:
        ink = colors.HexColor(shade)
        pdf.setStrokeColor(ink)
        pdf.setFillColor(ink)
        pdf.setLineWidth(1.5)
        pdf.line(legend_x, 735, legend_x + 18, 735)
        pdf.drawString(legend_x + 24, 732, label)
        previous = None
        for day in range(1, end.day + 1):
            temperature = rows.get(day, (None, None))[column]
            if temperature is None:
                previous = None
                continue
            point = (x(day), y(temperature))
            if previous is not None:
                pdf.line(*previous, *point)
            pdf.circle(*point, 2, stroke=0, fill=1)
            previous = point

    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica-Bold", 9)
    pdf.drawString(66, 513, "Datum")
    pdf.drawRightString(360, 513, "Höchstwert (°C)")
    pdf.drawRightString(515, 513, "Tiefstwert (°C)")
    pdf.setFont("Helvetica", 9)
    for day in range(1, end.day + 1):
        line_y = 500 - (day - 1) * 13
        high, low = rows.get(day, (None, None))
        pdf.drawString(66, line_y, start.replace(day=day).strftime("%d.%m.%Y"))
        pdf.drawRightString(360, line_y, "–" if high is None else f"{high:.1f}")
        pdf.drawRightString(515, line_y, "–" if low is None else f"{low:.1f}")
    pdf.drawString(66, 74, "Quelle: GeoSphere Austria, Stationsdaten v2 (1 d), CC BY 4.0")
    pdf.drawString(66, 60, "Ein Strich in der Tabelle kennzeichnet einen fehlenden Messwert.")
    pdf.save()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("monat", type=parse_month, metavar="MMJJ")
    start = parser.parse_args().monat
    days = calendar.monthrange(start.year, start.month)[1]
    end = min(start.replace(day=days), date.today() - timedelta(days=1))
    if end < start:
        parser.error("Für diesen Monat gibt es noch keine abgeschlossenen Tage.")

    output = Path.cwd() / f"salzburg-flughafen-{start:%Y-%m}.pdf"
    try:
        draw_pdf(output, start, end, days, load_values(start, end))
    except (URLError, TimeoutError, ValueError, KeyError, IndexError, OSError) as error:
        parser.exit(1, f"PDF konnte nicht erstellt werden: {error}\n")
    print(output)


if __name__ == "__main__":
    main()
