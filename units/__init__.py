"""Small unit conversions, standard library only."""

KM_PER_MILE = 1.609344
LB_PER_KG = 2.20462262185
CM_PER_INCH = 2.54
LB_PER_STONE = 14
ML_PER_FLOZ = 29.5735295625
KPA_PER_PSI = 6.894757293168
PSI_PER_BAR = 14.503773773
KJ_PER_KCAL = 4.184
MJ_PER_KWH = 3.6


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


def stones_to_lb(stones):
    return stones * LB_PER_STONE


def lb_to_stones(lb):
    return lb / LB_PER_STONE


def floz_to_ml(floz):
    return floz * ML_PER_FLOZ


def ml_to_floz(ml):
    return ml / ML_PER_FLOZ


def psi_to_kpa(psi):
    return psi * KPA_PER_PSI


def kpa_to_psi(kpa):
    return kpa / KPA_PER_PSI


def bar_to_psi(bar):
    return bar * PSI_PER_BAR


def psi_to_bar(psi):
    return psi / PSI_PER_BAR


def kcal_to_kj(kcal):
    return kcal * KJ_PER_KCAL


def kj_to_kcal(kj):
    return kj / KJ_PER_KCAL


def kwh_to_mj(kwh):
    return kwh * MJ_PER_KWH


def mj_to_kwh(mj):
    return mj / MJ_PER_KWH
