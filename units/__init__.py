"""Small unit conversions, standard library only."""

KM_PER_MILE = 1.609344
LB_PER_KG = 2.20462262185
CM_PER_INCH = 2.54
LITRES_PER_GALLON = 3.785411784
SQM_PER_SQFT = 0.09290304


def km_to_miles(km):
    return km / KM_PER_MILE


def miles_to_km(miles):
    return miles * KM_PER_MILE


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


def kg_to_lb(kg):
    return kg * LB_PER_KG


def lb_to_kg(lb):
    return lb / LB_PER_KG


def inches_to_cm(inches):
    return inches * CM_PER_INCH


def cm_to_inches(cm):
    return cm / CM_PER_INCH


def gallons_to_litres(gallons):
    return gallons * LITRES_PER_GALLON


def litres_to_gallons(litres):
    return litres / LITRES_PER_GALLON


def mph_to_kmh(mph):
    return mph * KM_PER_MILE


def kmh_to_mph(kmh):
    return kmh / KM_PER_MILE


def sqft_to_sqm(sqft):
    return sqft * SQM_PER_SQFT


def sqm_to_sqft(sqm):
    return sqm / SQM_PER_SQFT
